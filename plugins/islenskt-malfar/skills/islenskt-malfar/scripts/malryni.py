#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vélræn málrýni á íslenskum texta með opnum tólum Miðeindar.

Notkun:
    python malryni.py skra.txt [skra2.docx ...]   # málrýni á skrár (.txt, .md, .docx, .pptx)
    python malryni.py - < texti.txt               # málrýni á texta af staðalinntaki
    python malryni.py --beygja "þrír nýir starfsmenn félagsins"   # nafnliður í öllum föllum
    python malryni.py --json skra.txt             # ábendingar á JSON-sniði
    python malryni.py --djup skra.docx            # að auki tauganetslíkan Miðeindar (hægt, sjá neðar)

Uppsetning (einu sinni í hverri lotu):
    pip install reynir-correct            (bættu við --break-system-packages ef pip krefst þess)

Djúp málrýni (--djup) rennir hverri setningu að auki í gegnum tauganetslíkanið
mideind/yfirlestur-icelandic-correction-byt5 (CC BY-SA 4.0). Það grípur meðal
annars sundurskrifuð samsett orð og ranga tölu sagnar sem reglubundna vélin
sér ekki. Það þarf PyTorch, sækir 2,3 GB líkan við fyrstu keyrslu, notar um
3 GB vinnsluminni og tekur nokkrar sekúndur á setningu án skjákorts:
    pip install torch --index-url https://download.pytorch.org/whl/cpu
    pip install transformers

Byggir á GreynirCorrect og GreynirEngine frá Miðeind ehf. (MIT-leyfi) og BÍN,
Beygingarlýsingu íslensks nútímamáls (Stofnun Árna Magnússonar, CC BY-SA 4.0).

Ábendingar vélarinnar eru tillögur, ekki úrskurður. Sérnöfn, fagheiti og erlend
heiti eru oft ranglega „leiðrétt“ og vélin sér ekki allar villur.
"""
import json
import re
import sys

UPPSETNING = (
    "Pakkann reynir-correct vantar. Settu hann upp með:\n"
    "    pip install reynir-correct\n"
    "(bættu við --break-system-packages ef pip krefst þess) og keyrðu aftur."
)

# Ritvenjur skillsins sem GreynirCorrect grípur ekki, athugaðar með reglulegum segðum.
RITVENJUR = [
    (re.compile(r";"), "Semíkomma", "Semíkomma er aldrei notuð, settu kommu í staðinn."),
    (re.compile(r"—"), "Langt þankastrik", "Notaðu stutt strik (–) með bili báðum megin, aldrei langt (—)."),
    (re.compile(r"\w - \w"), "Bandstrik sem þankastrik", "Þankastrik er stutt strik (–), ekki bandstrik (-)."),
    (re.compile(r"[\"”](?=\w)|(?<=\s)“(?=\w)"), "Gæsalappir", "Íslenskar gæsalappir eru „svona“."),
    (re.compile(r"\d\.\d+\s?%"), "Tugabrot", "Tugabrot eru rituð með kommu: 12,5%."),
    (re.compile(r"\d\s%"), "Prósentumerki", "Ekkert bil á undan prósentumerki: 15%."),
    (re.compile(r"\b\d{1,3},\d{3}\b(?!,)"), "Þúsundaskil?", "Ef þetta er þúsundatala á að vera punktur: 1.500."),
    (re.compile(r"\b(\w{2,})\s+\1\b", re.IGNORECASE), "Tvítekið orð", "Sama orðið stendur tvisvar í röð."),
]


def efnisgreinar(texti):
    """Skiptir hráum texta eða Markdown í efnisgreinar. Línur sem er skipt í
    miðri setningu eru sameinaðar og Markdown-merki fjarlægð, annars sér
    vélin setningabrot og gefur falskar ábendingar."""
    ut, safn, i_koda = [], [], False

    def tomma():
        if safn:
            ut.append(" ".join(safn))
            safn.clear()

    for lina in texti.splitlines():
        l = lina.strip()
        if l.startswith("```"):
            i_koda = not i_koda
            tomma()
            continue
        if i_koda:
            continue
        if not l or l.startswith("|") or re.match(r"^[-=*_]{3,}$", l):
            tomma()  # auð lína, töflulína eða skillína
            continue
        nytt = re.match(r"^(#{1,6}\s+|[-*+]\s+|\d+[.)]\s+|>\s*)", l)
        if nytt:
            tomma()
            l = l[nytt.end():]
        l = re.sub(r"`[^`]*`", "", l)              # kóði í línu
        l = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l)  # tenglar
        l = re.sub(r"(\*\*|__|\*|_(?=\w)|(?<=\w)_)", "", l)  # feitletrun og skáletrun
        if l:
            safn.append(l)
            if lina.lstrip().startswith("#"):
                tomma()  # fyrirsögn er sjálfstæð
    tomma()
    return ut


def lesa_skra(slod):
    """Skilar texta skráar sem lista af efnisgreinum."""
    s = slod.lower()
    if slod == "-":
        return efnisgreinar(sys.stdin.read())
    if s.endswith(".docx"):
        import docx  # python-docx

        d = docx.Document(slod)
        greinar = [p.text for p in d.paragraphs]
        for t in d.tables:
            for r in t.rows:
                for c in r.cells:
                    greinar.extend(p.text for p in c.paragraphs)
        return greinar
    if s.endswith(".pptx"):
        from pptx import Presentation  # python-pptx

        greinar = []
        for glaera in Presentation(slod).slides:
            for form in glaera.shapes:
                if form.has_text_frame:
                    greinar.extend(p.text if hasattr(p, "text") else "".join(r.text for r in p.runs)
                                   for p in form.text_frame.paragraphs)
        return greinar
    with open(slod, encoding="utf-8") as f:
        return efnisgreinar(f.read())


def ritvenjur(lina):
    ut = []
    for regla, heiti, skyring in RITVENJUR:
        for m in regla.finditer(lina):
            a, b = max(0, m.start() - 20), min(len(lina), m.end() + 20)
            ut.append({"kodi": "RITVENJA", "heiti": heiti, "i_texta": lina[a:b].strip(), "skyring": skyring})
    return ut


def malryni(greinar):
    try:
        import reynir_correct as rc
    except ImportError:
        sys.exit(UPPSETNING)
    nidurstodur = []
    for nr, grein in enumerate(greinar, 1):
        if not grein.strip():
            continue
        abendingar = ritvenjur(grein)
        try:
            for efnisgrein in rc.check(grein):
                for setning in efnisgrein:
                    for a in getattr(setning, "annotations", None) or []:
                        abendingar.append({
                            "kodi": a.code,
                            "vidvorun": bool(a.is_warning),
                            "i_texta": a.original or "",
                            "tillaga": a.suggest or "",
                            "skyring": a.text + ((" " + a.detail) if a.detail else ""),
                            "setning": setning.tidy_text,
                        })
        except Exception as e:  # vélin má ekki stöðva yfirferðina
            abendingar.append({"kodi": "VILLA", "skyring": "Málrýnivélin réð ekki við efnisgreinina: %s" % e})
        if abendingar:
            nidurstodur.append({"efnisgrein": nr, "texti": grein.strip(), "abendingar": abendingar})
    return nidurstodur


def laesileiki(greinar):
    """Læsileikamat (Flesch-Kincaid, aðlagað íslensku) og sjaldgæf orð í textanum.
    Hærri tala þýðir léttari texta. Skilar None ef matið tekst ekki."""
    try:
        import reynir_correct as rc

        texti = "\n".join(g for g in greinar if g.strip())
        if len(texti.split()) < 30:
            return None  # of stuttur texti gefur ómarktækt mat
        stig = rc.FleschKincaidScorer.get_score_from_text(texti)
        umsogn = str(rc.FleschKincaidScorer.get_feedback(stig))
        sjaldgaef = [o for o, _ in rc.RareWordsFinder().get_rare_words_from_text(texti, max_words=15)]
        return {"stig": round(stig, 1), "umsogn": umsogn, "sjaldgaef_ord": sjaldgaef}
    except Exception:
        return None


BYT5 = "mideind/yfirlestur-icelandic-correction-byt5"


def djup(greinar):
    """Rennir hverri setningu í gegnum ByT5-leiðréttingarlíkan Miðeindar og skilar
    þeim setningum sem líkanið vill breyta, sem lista af (upphafleg, tillaga)."""
    try:
        import torch
        from transformers import AutoTokenizer, T5ForConditionalGeneration
        from tokenizer import split_into_sentences
    except ImportError:
        sys.exit("Djúp málrýni þarf PyTorch og transformers:\n"
                 "    pip install torch --index-url https://download.pytorch.org/whl/cpu\n"
                 "    pip install transformers")
    setningar = []
    for g in greinar:
        if g.strip():
            for st in split_into_sentences(g, original=True):
                st = st.strip()
                # Líkanið er þjálfað á stökum setningum og tekur mest 512 bæti
                if len(st.split()) >= 4 and len(st.encode("utf-8")) <= 450:
                    setningar.append(st)
    if not setningar:
        return []
    tok = AutoTokenizer.from_pretrained(BYT5)
    likan = T5ForConditionalGeneration.from_pretrained(BYT5)
    likan.eval()
    ut = []
    for i in range(0, len(setningar), 8):
        hopur = setningar[i:i + 8]
        inn = tok(hopur, return_tensors="pt", padding=True)
        with torch.no_grad():
            svar = likan.generate(**inn, max_length=512, num_beams=1)
        for upphafleg, tillaga in zip(hopur, tok.batch_decode(svar, skip_special_tokens=True)):
            if tillaga.strip() != upphafleg:
                ut.append((upphafleg, tillaga.strip()))
        print("  ... djúp málrýni: %d/%d setningar" % (min(i + 8, len(setningar)), len(setningar)), file=sys.stderr)
    return ut


def prenta_djup(breytingar):
    print("\n== Djúp málrýni (ByT5): %d setningar sem líkanið vill breyta ==" % len(breytingar))
    for upphafleg, tillaga in breytingar:
        print("\n  Í texta: %s\n  Tillaga: %s" % (upphafleg, tillaga))
    if not breytingar:
        print("Líkanið leggur ekki til neinar breytingar.")


def prenta(skra, nidurstodur):
    fjoldi = sum(len(n["abendingar"]) for n in nidurstodur)
    print("== %s: %d ábendingar ==" % (skra, fjoldi))
    for n in nidurstodur:
        print("\n[efnisgrein %d] %s" % (n["efnisgrein"], n["texti"][:200]))
        for a in n["abendingar"]:
            if a["kodi"] == "RITVENJA":
                print("  RITVENJA  %s: „%s“. %s" % (a["heiti"], a["i_texta"], a["skyring"]))
            elif a["kodi"] == "VILLA":
                print("  VILLA     %s" % a["skyring"])
            else:
                print("  %-9s „%s“ -> „%s“. %s" % (a["kodi"], a["i_texta"], a["tillaga"], a["skyring"]))
    if not fjoldi:
        print("Engar ábendingar frá vélinni. Það þýðir ekki að textinn sé villulaus.")


def prenta_laesileika(mat):
    if not mat:
        return
    print("\nLæsileiki: %s (%s). Hærri tala þýðir léttari texta." % (str(mat["stig"]).replace(".", ","), mat["umsogn"]))
    if mat["sjaldgaef_ord"]:
        print("Sjaldgæf orð (athugaðu hvort lesandinn þekkir þau): " + ", ".join(mat["sjaldgaef_ord"]))


def beygja(nafnlidur):
    try:
        from reynir import NounPhrase
    except ImportError:
        sys.exit(UPPSETNING)
    nl = NounPhrase(nafnlidur)
    if not nl.parsed:
        print("Tókst ekki að greina nafnliðinn. Flettu stökum orðum upp í BÍN.")
        return
    for heiti, mynd in (("nf.", nl.nominative), ("þf.", nl.accusative), ("þgf.", nl.dative), ("ef.", nl.genitive)):
        print("%-5s %s" % (heiti, mynd))
    print("Kyn: %s, tala: %s" % (nl.gender, nl.number))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[1] == "--beygja":
        beygja(" ".join(argv[2:]))
        return 0
    rofar = [a for a in argv[1:] if a in ("--json", "--djup")]
    sem_json, med_djup = "--json" in rofar, "--djup" in rofar
    skrar = [a for a in argv[1:] if a not in rofar]
    allt = {}
    for skra in skrar:
        greinar = lesa_skra(skra)
        nidurstodur = malryni(greinar)
        mat = laesileiki(greinar)
        allt[skra] = {"efnisgreinar": nidurstodur, "laesileiki": mat}
        breytingar = djup(greinar) if med_djup else None
        if med_djup:
            allt[skra]["djup"] = [{"i_texta": a, "tillaga": b} for a, b in breytingar]
        if not sem_json:
            prenta(skra, nidurstodur)
            prenta_laesileika(mat)
            if med_djup:
                prenta_djup(breytingar)
    if sem_json:
        json.dump(allt, sys.stdout, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

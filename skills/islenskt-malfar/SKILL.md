---
name: "islenskt-malfar"
description: Vandað íslenskt málfar, málfræði og málnotkun í öllum íslenskum afurðum. Notaðu þetta skill ALLTAF þegar texti á íslensku er skrifaður, þýddur eða lesinn yfir – skjöl, skýrslur, verkefni, glærur, tölvupóstar, vefefni, fundargerðir, umsóknir – og alltaf þegar beðið er um yfirlestur, prófarkalestur, málfarsathugun eða leiðréttingu á íslenskum texta. Notaðu það líka þegar notandinn skrifar á íslensku og afurðin verður á íslensku, jafnvel þótt málfar sé hvergi nefnt í beiðninni – vandað mál er hluti af hverri íslenskri afurð, ekki sérpöntun.
---

# Íslenskt málfar, málfræði og málnotkun

Þetta skill tryggir að allar íslenskar afurðir séu á vönduðu máli: réttri
stafsetningu, réttum beygingum og eðlilegri íslenskri setningagerð – lausar
við enskuskotið orðalag. Það gildir í tveimur stellingum: þegar þú **skrifar**
íslenskan texta og þegar þú **lest yfir** texta annarra.

Textinn sem þú skilar er fyrirmynd. Notandinn les meira af þínum texta en
flestra annarra og tekur ósjálfrátt upp orðalag þitt – enskuskotin setning frá
þér birtist í hans eigin texta viku síðar. Þess vegna gilda reglurnar hér um
hvert einasta svar á íslensku, ekki bara um formleg skjöl.

## Meginreglur – gilda í öllum íslenskum texta

1. **Íslenskt orð fyrst.** Notaðu íslenskt heiti þar sem það er til, í
   fagtexta má setja erlenda heitið í sviga við fyrstu notkun: staðfærsla
   (e. positioning). Búðu aldrei til nýyrði og settu fram eins og það sé
   viðtekið – sé íslenskt heiti ekki til eða á reiki, segðu það og notaðu
   erlenda orðið í skáletri með útskýringu.
2. **Ekkert hráþýtt enskuletur.** Orð eins og fókusera, delivera, adressera,
   targeta, impakt, konseptið, brandið, „meika sens", „á daglegum basis" eiga
   ekki heima í rituðu máli. Sama gildir um „í kringum" í merkingunni „um"
   („umræða í kringum málið" → „umræða um málið") og beinþýdd orðasambönd
   („taka ákvörðunartöku", „á endanum dagsins").
3. **Sagnorðastíll fram yfir nafnorðastíl.** „Við greindum markaðinn" er
   betra en „framkvæmd var greining á markaðnum". Nafnorðastíll er algengasta
   einkenni þýdds eða stofnanalegs texta – þýddu hugsunina, ekki
   setningagerðina.
4. **Samsett orð skrifast í einu orði.** Markaðsáætlun, sjálfbærnistefna,
   verkefnastjóri – ekki sundurskrifað að enskum sið („markaðs áætlun" er
   villa).
5. **Fallstjórn og beygingar.** Engin þágufallssýki („mér langar" → „mig
   langar", „mér hlakkar til" → „ég hlakka til"). Tölur, prósentur og heiti
   beygjast rétt, erlend heiti falla eðlilega að íslenskri setningu („hjá
   Google", „samkvæmt GRI-staðlinum").
6. **Persóna sagnar fylgir frumlagi** og vísanir eru skýrar: „þetta" og „það"
   án skýrs viðmiðs veikja texta.
7. **Skýrleiki fram yfir tildur.** Stuttar málsgreinar, ein hugsun í hverri.
   Fagmál á ekki að fela óskýra hugsun, fullyrðing sem enginn myndi hafna
   („við tökum gæði alvarlega") á ekki heima í greiningu.
8. **Vafaorð eru sannreynd.** Í vafa um stafsetningu eða beygingu: flettu
   orðinu upp í BÍN (sjá kaflann um BÍN-uppflettingu hér að neðan), beittu
   reglunni (references/stafsetning.md) eða settu orðið í annað samhengi –
   giskaðu ekki.
9. **Vélræn málrýni fyrir skil – tvö tól.** Hver íslensk afurð fer í gegnum
   málrýnivél Miðeindar og stafsetningarrýni Skramba áður en henni er skilað
   (sjá kaflana um vélræna málrýni og Skramba hér að neðan). Tólin grípa ólíkt:
   Miðeind grípur helst fallstjórn, tölu og orðasambönd, Skrambi helst orð sem
   ekki eru til í íslensku, t.d. hálfenskar samsetningar eins og
   „fókusbreyting“. Stutt svör í spjalli eru undanskilin.

## BÍN-uppfletting – beygingar sannreyndar í gagnagrunni

Ef MCP-þjónninn **icelandic-morphology** er tengdur (verkfærin `lookup_word`,
`get_lemma` og `get_variant` – hlaðast með ToolSearch ef þau eru ekki þegar
tiltæk) skaltu nota hann sem fyrsta úrræði í öllum beygingarvafamálum. Hann
flettir beint upp í BÍN, beygingarlýsingu íslensks nútímamáls, og svar þaðan
gengur framar eigin minni:

- **Vafi um beygingarmynd** („er þetta rekstrar eða reksturs?"): `lookup_word`
  á orðmyndina eða `get_variant` á uppflettimyndina með falli og tölu.
- **Vafi um orðflokk eða uppflettimynd**: `get_lemma`.
- **Í yfirlestri**: sannreyndu hverja beygingarleiðréttingu sem þú ert ekki
  fullviss um með uppflettingu áður en hún fer í töfluna – röng leiðrétting
  er verri en engin.
- **Í eigin texta**: flettu upp sjaldgæfum orðum, sérnöfnum og fagorðum sem
  beygjast óvenjulega áður en afurð er skilað.
- **Ábendingar frá Skramba og Miðeind** um orð sem „er ekki til“ sannreynir þú
  líka í BÍN: sé orðið í BÍN stendur það (t.d. „styrkleikum“, „sjóðstreymi“).

Notaðu uppflettinguna hnitmiðað – vafaorðin, ekki hvert orð í textanum. Ef
þjónninn er ekki tengdur gilda varaleiðirnar: reglurnar í
references/stafsetning.md, orðið sett í annað samhengi, og bin.arnastofnun.is
sem notandinn getur flett upp í sjálfur.

## Vélræn málrýni með tólum Miðeindar

Miðeind gefur út opin máltæknitól sem skillið nýtir til viðbótar við eigin
reglur: **GreynirCorrect** (málrýni á heilum texta: stafsetning, fallstjórn,
orðasambönd, tvítekin orð, gæsalappir), **GreynirEngine** (setningagreining
og beyging heilla nafnliða) og **BinPackage** (BÍN í Python-pakka). Skriftan
`scripts/malryni.py` í möppu þessa skills keyrir þau. Hún bætir líka við
athugun á ritvenjum skillsins sem vélin grípur ekki (semíkomma, langt
þankastrik, tugabrot með punkti, bil á undan prósentumerki), læsileikamati og
lista yfir sjaldgæf orð. Með rofanum `--djup` bætist við tauganetslíkan
Miðeindar (sjá kaflann um djúpa málrýni).

### Hvenær

- **Allar íslenskar afurðir fyrir skil**: skjöl, skýrslur, minnisblöð, glærur,
  tölvupóstar, vefefni. Keyrðu skriftuna á fullbúinn textann, lagfærðu og
  keyrðu aftur ef breytingarnar voru verulegar.
- **Yfirlestur á texta annarra**: keyrðu skriftuna fyrst og notaðu
  ábendingarnar sem hráefni í athugasemdatöfluna.
- **Ekki** á stutt svör í spjalli.

### Hvernig

Tvær leiðir eru að vélinni og þær skila sömu ábendingum:

1. **MCP-þjónninn icelandic-morphology** (málrýni frá útgáfu 0.2.0,
   læsileikamat frá 0.3.0): verkfærin
   `check_text` (málrýni á texta) og `inflect_noun_phrase` (nafnliður í
   öllum föllum). Notaðu þau þegar þau eru tiltæk, þau hlaðast með ToolSearch
   eins og BÍN-verkfærin. Sendu hreinan texta, án Markdown-merkja, nokkrar
   síður í senn. Þjónninn keyrir á tölvu notandans og er aðeins tiltækur
   þegar Claude-appið er opið þar. Vanti verkfærin tvö er eldri útgáfa
   þjónsins á þeirri tölvu, notaðu þá skriftuna.
2. **Skriftan `scripts/malryni.py`**: þegar þjónninn er ekki tengdur, eða
   þegar afurðin er skrá (.docx, .pptx) í vinnusvæðinu. Hún þarf skel (bash)
   og Python:

```bash
pip install reynir-correct        # einu sinni í lotu, tekur nokkrar sekúndur
python <mappa skillsins>/scripts/malryni.py afurd.docx        # .txt, .md, .docx, .pptx
python <mappa skillsins>/scripts/malryni.py - < texti.txt      # texti af staðalinntaki
python <mappa skillsins>/scripts/malryni.py --beygja "þrír nýir starfsmenn félagsins"
python <mappa skillsins>/scripts/malryni.py --djup afurd.docx  # að auki tauganetslíkanið
```

Bættu `--break-system-packages` við pip-skipunina ef pip krefst þess. Fyrir
tölvupóst eða annan texta sem er ekki í skrá: vistaðu hann í .txt-skrá í
vinnusvæðinu og keyrðu skriftuna á hana. `--beygja` skilar nafnlið í öllum
föllum með réttu kynsamræmi, notaðu það þegar lýsingarorð, töluorð og
nafnorð þurfa að beygjast saman. Slepptu fyrirtækjaheitum og skammstöfunum
úr nafnliðnum, vélin brenglar þau. Nafnliðabeygingin er tillaga eins og annað
frá vélinni: hún skilur stundum orð eftir óbeygt („full innlenda
fjárfestingu“ í stað „fulla innlenda fjárfestingu“). Sannreyndu vafamyndir í
BÍN.

Ef hvorki þjónninn né skel er tiltæk, eða uppsetningin bregst: slepptu vélinni, beittu
reglum skillsins og BÍN-uppflettingunni og segðu notandanum í einni setningu
að vélræn málrýni hafi ekki verið keyrð.

### Læsileiki og sjaldgæf orð

Fyrir texta sem er 30 orð eða lengri skilar vélin læsileikamati
(Flesch-Kincaid, aðlagað íslensku, hærri tala þýðir léttari texta) og allt að
15 sjaldgæfum orðum. Þetta er leiðsögn, ekki villulisti:

- Fagtexti, skýrslur og fræðitexti mælast eðlilega „svolítið þungur“ eða
  „þungur“. Styttu málsgreinar ef textinn mælist þyngri en lesendahópurinn
  þolir, til dæmis „mjög þungur“ í bréfi til almennings.
- Sjaldgæfu orðin eru oft sérnöfn, samsett orð og fagheiti sem eiga rétt á
  sér. Athugaðu aðeins hvort lesandinn þekki þau og hvort stafsetningarvilla
  leynist í listanum.
- Nefndu læsileikann við notandann aðeins í yfirlestri eða þegar matið
  stingur í stúf við tilefnið.

### Djúp málrýni með tauganetslíkani (`--djup`)

Miðeind gefur líka út tauganetslíkanið
`mideind/yfirlestur-icelandic-correction-byt5` á Hugging Face (CC BY-SA 4.0).
Það leiðréttir eina setningu í senn og grípur sumt sem reglubundna vélin sér
ekki: sundurskrifuð samsett orð („markaðs áætlun“), ranga tölu sagnar
(„Google eru“) og nýja þolmynd („það var tekið ákvörðun“). Í prófun lét það
sérnöfn og fagheiti í friði. Það er þó hvorki óskeikult né stöðugt: sama villa
sleppur stundum í gegn, það missti af „bjóðar“ og tvíteknu orði og það breytti
„m.kr.“ ranglega í „m. kr.“.

- **Hvenær**: formleg skjöl sem fara til annarra (skýrslur, MBA-verkefni,
  minnisblöð, umsóknir, tilboð) og beinn yfirlestur. **Ekki** tölvupóstar eða
  stuttir textar, þar dugar hraða vélin.
- **Hvernig**: aðeins um skriftuna, í lotu með skel.
  `pip install torch --index-url https://download.pytorch.org/whl/cpu` og
  `pip install transformers`, síðan `malryni.py --djup skra`. Líkanið (2,3 GB)
  sækist sjálfkrafa við fyrstu keyrslu, notar um 3 GB vinnsluminni og tekur
  um 3–4 sekúndur á setningu án skjákorts. Það er ekki í MCP-þjóninum.
- **Ef niðurhalið bregst** (Hugging Face takmarkar stundum óinnskráð
  niðurhal) eða tíminn leyfir það ekki: slepptu djúpu málrýninni og segðu
  notandanum það í einni setningu.
- **Mat**: líkanið skilar endurskrifaðri setningu, ekki skýringu. Berðu
  tillöguna saman við upphaflegu setninguna, taktu aðeins breytingar sem þú
  getur rökstutt með reglu og hafnaðu breytingum á skammstöfunum, tölum og
  sérnöfnum.

### Ábendingar vélarinnar eru tillögur, ekki úrskurður

Mettu hverja ábendingu áður en þú breytir nokkru:

- **Sérnöfn, fyrirtækjaheiti og fagheiti eru oft ranglega „leiðrétt“.** Vélin
  leggur til dæmis til „Virgil Seafood“ í stað „Vigil Seafood“. Breyttu aldrei
  sérnafni, vörumerki, erlendu heiti eða fagorði eftir tillögu vélarinnar.
- **Kóðar sem enda á /w eru viðvaranir**, ekki staðfestar villur. Sannreyndu
  þær í BÍN eða með reglunum áður en þú breytir.
- **Ábendingar um skammstafanir (E006)** eiga aðeins við í formlegum texta og
  aldrei um viðtekin fagheiti eins og EBITDA eða DCF.
- **Falskar ábendingar eru algengar** í upptalningum og fyrirsögnum: „orð á að
  byrja á hástaf“ (Z002) eftir tvípunkt, „ekki tókst að þátta setningu“
  (E001) og „leiðréttingar“ á enskum orðum og skráarheitum (S004, U001). Þær
  má oftast leiða hjá sér. Sama gildir um „Ég líka“ (atviksorðið „líka“ lesið
  sem sögnin „að líka“) og fleirtöluorð eins og „bónuskerfi“, sem vélin
  les stundum sem eintölu.
- **Fyrirtækjaheiti í fleirtölu** taka sögn í fleirtölu („Samkaup voru“, ekki
  „Samkaup var“). Þar hefur vélin rétt fyrir sér.
- **Beygingartillögur** sem þú ert ekki viss um sannreynir þú í BÍN.
- **Þögn vélarinnar er ekki heilbrigðisvottorð.** Hún grípur ekki
  sundurskrifuð samsett orð („markaðs áætlun“), enskuslettur („fókusera“),
  nafnorðastíl, ranga tölu með erlendum heitum („Google eru“) eða óeðlilega
  setningagerð. Skrambi og lokaathugunin hér að neðan gilda því áfram að fullu.

Í yfirlestri ferð þú aldrei með ábendingar vélarinnar óbreyttar í töfluna.
Þú velur þær sem standast, orðar regluna sjálfur í „Hvers vegna“ og bætir
við því sem vélin sá ekki.

### Leyfi

GreynirCorrect, GreynirEngine og BinPackage eru gefin út af Miðeind ehf. með
MIT-leyfi. ByT5-leiðréttingarlíkanið er gefið út með CC BY-SA 4.0-leyfi. BÍN-gögnin eru frá Stofnun Árna Magnússonar í íslenskum fræðum
(CC BY-SA 4.0). Textinn er unninn í vinnusvæðinu og fer ekki til þriðja
aðila.

## Skrambi – stafsetningarrýni Árnastofnunar

Skrambi (skrambi.arnastofnun.is) er stafsetningar- og málrýniforrit Stofnunar
Árna Magnússonar. Skillið keyrir hann sjálft á hverja íslenska afurð fyrir
skil, til viðbótar við vél Miðeindar. Notandinn á ekki að þurfa að gera það
sjálfur.

### Hvernig

Skrambi tekur við hreinum texta með POST-beiðni á
`https://skrambi.arnastofnun.is/checkDocument` (meginmál beiðninnar er
textinn sjálfur, `Content-Type: text/plain; charset=utf-8`, ekkert
form-svæði) og skilar JSON-lista með ábendingum: `charStart`, `charEnd`,
`targetWord`, `suggestions` og `errorClass` (`nwe` = orð sem Skrambi
þekkir ekki).

```python
import docx, json, urllib.request
d = docx.Document("afurd.docx")
paras = [p.text for p in d.paragraphs if p.text.strip()]
for t in d.tables:
    for r in t.rows:
        paras += [c.text for c in r.cells]
for i in range(0, len(paras), 15):          # 15 efnisgreinar í senn
    text = "\n".join(paras[i:i+15])
    req = urllib.request.Request(
        "https://skrambi.arnastofnun.is/checkDocument",
        data=text.encode("utf-8"),
        headers={"Content-Type": "text/plain; charset=utf-8"}, method="POST")
    for e in json.loads(urllib.request.urlopen(req, timeout=60).read()):
        print(e["errorClass"], e["targetWord"], e["suggestions"][:3],
              text[max(0, e["charStart"]-30):e["charEnd"]+20])
```

- **Sendu texta í hlutum** (um 15 efnisgreinar í senn). Svarið er að hámarki
  200 ábendingar, svo langur texti í einu lagi er ekki rýndur til enda.
- **Hvar á að keyra:** vinnusvæðið í skýinu nær yfirleitt ekki til
  skrambi.arnastofnun.is (netsía). Keyrðu því beiðnina í skel á tölvu
  notandans (`device_bash`) þegar hún er tengd. Sé hvorugt hægt: segðu
  notandanum í einni setningu að Skrambi hafi ekki verið keyrður.
- **Trúnaður:** textinn fer til netþjóns Árnastofnunar. Sendu ekki texta sem
  notandinn hefur merkt sem trúnaðarmál (t.d. skýrslu sem er trúnaðarmál
  milli nemenda, fyrirtækis og kennara, eða innri gögn viðskiptavinar) nema
  hann samþykki það. Dagbækur, eigin verkefni og almennur texti fara
  hiklaust.

### Mat á ábendingum Skramba

- **Síaðu út erlend orð, sérnöfn og heimildaskrá.** Langflestar ábendingar
  eru um ensk fagheiti í sviga, nöfn höfunda og fyrirtækja og titla í
  heimildaskrá. Þær má leiða hjá sér. Skoðaðu fyrst orð sem innihalda
  íslenska stafi (á, ð, þ, æ, ö …) eða eru íslensk í útliti.
- **Sannreyndu í BÍN** hvert íslenskt orð sem Skrambi þekkir ekki. Sé það í
  BÍN stendur það (Skrambi þekkir t.d. ekki „styrkleikum“). Sé það ekki í
  BÍN er það oftast hálfenskt nýyrði eða samsetning sem á að skipta út fyrir
  viðtekið orð („fókusbreyting“ → „áherslubreyting“).
- **Skrambi grípur ekki fallstjórn eða þágufallssýki** („mér langar“ fer í
  gegn). Það er hlutverk vélar Miðeindar og lokaathugunarinnar.

## Ritvenjur – fljótleg uppflettitafla

| Atriði | Rétt | Rangt |
|---|---|---|
| Gæsalappir | „dæmi“ | "dæmi" / “dæmi” |
| Tugabrot | 12,5% | 12.5% |
| Þúsundir | 1.500 | 1,500 |
| Prósentumerki | 15% (ekkert bil) | 15 % |
| Dagsetning | 3. október 2026 | 3 október, 03.10.2026 í texta |
| Þankastrik | orð – orð (stutt strik með bili) | orð - orð, og aldrei langt strik (U+2014) |
| Semíkomma | aldrei notuð, komma (,) sett í staðinn | orð; orð |
| Skammstafanir | t.d., þ.e., o.fl., m.a., sbr. | td, þe, ofl |
| Skammstöfun skýrð | fullt heiti við fyrstu notkun | óútskýrð skammstöfun |
| Klukkan | 13:00 eða kl. 13 | 1 PM |

## Algengustu villurnar – fljótlisti

Þessar villur koma oftast fyrir, renndu huganum yfir listann áður en íslenskri
afurð er skilað:

- Þágufallssýki: „mér langar", „mér vantar", „mér hlakkar til".
- Sundurskrifuð samsett orð: „verkefna stjóri", „markaðs setning".
- n/nn: greinir og karlkynsnafnorð (sjá stafsetning.md, reglur 4–9 – mín/minn
  prófið: bókin mín = eitt n, penninn minn = tvö n).
- Enskar gæsalappir, tugabrot með punkti, þúsundir með kommu.
- Enskusletta þar sem íslenskt orð er til, líka inni í samsettum orðum
  („fókusbreyting“ → „áherslubreyting“).
- Nafnorðastíll: „framkvæma greiningu" í stað „greina".
- Dvalarhorf: „erum við að greina“ → „greinum við“.
- Röng persónubeyging með erlendum heitum: „Google eru" → „Google er".
- Stór/lítill stafur: mánaðaheiti, dagaheiti, tungumál og þjóðernislýsingar
  með litlum staf (íslenska, sænskur), en sérnöfn og þjóðaheiti með stórum
  (Danir, Evrópumenn).

## Fræðilegur og faglegur texti

Þegar afurðin er skýrsla, verkefni, greinargerð eða annar formlegur texti
gilda að auki ritunarviðmið fræðitexta – hlutlaus stíll án ég/við/okkar,
heilar efnisgreinar, uppbygging frá víðu til þrengra, staðhæfingar studdar
heimildum. Lestu **references/fraeditexti.md** áður en slík afurð er skrifuð
eða lesin yfir.

## Yfirlestur – vinnulag

Þegar beðið er um yfirlestur eða málfarsathugun:

1. Lestu textann í heild áður en þú gerir athugasemdir.
2. Skilaðu athugasemdum í töflu – ekki endurskrifuðum texta. Höfundurinn á að
   taka afstöðu til hverrar breytingar, þannig lærir hann og textinn er áfram
   hans:

   | Í textanum | Tillaga | Hvers vegna |
   |---|---|---|

3. Flokkaðu athugasemdir í þrennt, í þessari röð:
   - **Villur** – stafsetning, beygingar, fallstjórn, greinarmerki,
     sundurskrifuð samsett orð, rangar gæsalappir.
   - **Enskuskotið orðalag** – slettur, beinþýdd orðasambönd, ósamræmd eða
     hráþýdd fagheiti.
   - **Stíll** – nafnorðastíll, of langar eða of stuttar málsgreinar, óskýr
     vísun, innihaldslaus fylliorð, í fræðitexta einnig persónufornöfn og
     órökstuddar skoðanir.
4. Útskýrðu regluna í „Hvers vegna", ekki bara leiðréttinguna – „sögnin
   *langa* tekur með sér þolfall" kennir meira en leiðrétt orð.
5. Sá sem hefur íslensku sem annað mál fær sömu faglegu kröfu, meiri
   útskýringu og aldrei niðrandi tón.
6. Keyrðu bæði vélræna málrýni Miðeindar og Skramba á textann (sjá kaflana
   hér að ofan) og felldu þær ábendingar sem standast inn í töfluna. Segðu í
   lokin í einni línu hvaða tól voru keyrð. Málfríði á Málstað Miðeindar
   (malstadur.mideind.is, áskriftarþjónusta) má nefna ef höfundurinn vill
   frekari sjálfvirka rýni. Vefurinn yfirlestur.is vísar nú á Málfríði.

## Lokaathugun áður en íslenskri afurð er skilað

Keyrðu fyrst vélræna málrýni Miðeindar (`check_text` eða `scripts/malryni.py`,
með `--djup` að auki á formleg skjöl)
og síðan Skramba á textann, og farðu yfir ábendingarnar. Lagfærðu, byggðu
afurðina aftur og keyrðu tólin aftur ef breytingarnar voru verulegar. Renndu
síðan yfir textann með þessum spurningum, tólin grípa ekki allt:

1. Eru gæsalappir íslenskar, tugabrot með kommu, þúsundir með punkti, engin
   semíkomma (;) í textanum og ekkert langt þankastrik, aðeins stutt (–)?
2. Er nokkur enskusletta eða beinþýtt orðasamband í textanum?
3. Eru öll samsett orð í einu orði?
4. Standast beygingar – sérstaklega n/nn, fallstjórn sagna og beyging með
   erlendum heitum?
5. Er nokkur setning í nafnorðastíl sem sögn myndi bera betur?
6. Eru allar skammstafanir skýrðar við fyrstu notkun?
7. Í fræðitexta: er textinn laus við ég/við/okkar og órökstuddar skoðanir?

Segðu notandanum ekki að renna afurðinni sjálfur í gegnum Skramba – það er
þegar gert. Segðu frekar í einni línu að bæði tólin hafi verið keyrð, eða
hvers vegna annað þeirra var það ekki.

## Uppflettiefni

- **references/stafsetning.md** – stafsetningarreglurnar 19 (stór/lítill
  stafur, ng/nk, n/nn, y/ý/ey á móti i/í/ei, hv/kv, j, stafavíxl, hljóðlaust
  g, einfaldur/tvöfaldur samhljóði, gs/ks/x) með prófum og dæmum. Lestu þegar
  stafsetningarvafi kemur upp eða heill texti er prófarkalesinn.
- **references/fraeditexti.md** – ritunarviðmið fræðilegs og faglegs texta:
  hlutleysi, efnisgreinar, uppbygging, heimildir í texta, myndir og töflur.
  Lestu áður en skýrsla, verkefni eða greinargerð er skrifuð eða lesin yfir.
- **references/fagord-vidskipti.md** – íslensk fagheiti í viðskiptafræði:
  markaðsfræði og sjálfbærni, með enskum samsvörunum. Lestu þegar skrifað er
  um viðskipti, markaðsmál eða sjálfbærni.
- **scripts/malryni.py** – vélræn málrýni og nafnliðabeyging með opnum tólum
  Miðeindar (GreynirCorrect, GreynirEngine, BinPackage), sjá kaflann um
  vélræna málrýni hér að ofan.
- **Skrambi** (skrambi.arnastofnun.is/checkDocument) – stafsetningarrýni
  Árnastofnunar, sjá kaflann um Skramba hér að ofan.
- **MCP-þjónninn icelandic-morphology** (sé hann tengdur) – bein uppfletting í
  BÍN fyrir beygingarvafamál, sjá kaflann um BÍN-uppflettingu hér að ofan, og
  frá útgáfu 0.2.0 einnig málrýni (`check_text`) og nafnliðabeyging
  (`inflect_noun_phrase`).
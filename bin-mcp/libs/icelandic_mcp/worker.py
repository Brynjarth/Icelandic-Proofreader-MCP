"""Run one BÍN lookup for the .NET host over UTF-8 JSON pipes."""

import json
import sys

from .morphology import get_lemma, get_variant, lookup_word


TOOLS = {
    "get_lemma": get_lemma,
    "get_variant": get_variant,
    "lookup_word": lookup_word,
}


def main():
    request = json.load(sys.stdin)
    tool = TOOLS[request["tool"]]
    try:
        result = {"result": tool(**request["arguments"])}
    except ValueError as error:
        result = {"error": str(error)}
    json.dump(result, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()

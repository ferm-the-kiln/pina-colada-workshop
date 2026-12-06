"""FUNCTION: Clean Company Name. One company name without legal endings and noise, plus a match key.

This file is the Clay code step, word for word. Clay runs `handler(context)`.
The tests run the same file with a fake context. Code only: 0 credits.

clean_name keeps the case people read ("Corvina Foods"). match_key is for comparing two names:
lower case, no punctuation, no legal ending, no leading "the" ("corvina foods").

Rules, first match wins:
  blank name                                   -> skip   BLANK
  nothing left after the clean, or one letter  -> review WEAK_NAME
  only generic words left ("holding group")    -> review WEAK_NAME
  a legal ending or noise was taken off        -> ok     CLEANED
  anything else                                -> ok     OK
"""
import re

# Legal endings, as words after the clean (dots and commas are gone by then). Add yours.
LEGAL_ENDINGS = [
    "gmbh & co kg", "gmbh & co", "ag & co kg", "ag & co", "se & co kg",  # before "kg" and "co"
    "incorporated", "inc", "corporation", "corp", "company", "co", "limited", "ltd", "llc", "llp", "lp",
    "plc", "gmbh", "ag", "kg", "ug", "sa", "sl", "slu", "sas", "sarl", "srl", "spa", "bv", "nv",
    "oy", "oyj", "ab", "as", "asa", "aps", "pty", "pte", "kk", "sp z o o", "s de rl de cv", "sa de cv",
]
GENERIC = frozenset(["holding", "holdings", "group", "international", "global", "company", "the",
                     "services", "solutions", "and", "of"])


def _get(context, name):
    try:
        value = context.get_input(name)
    except Exception:
        value = None
    return "" if value is None else str(value).strip()


def _out(status, reason, clean_name="", match_key=""):
    return {"status": status, "reason": reason, "clean_name": clean_name, "match_key": match_key}


def _squeeze(text):
    return " ".join(text.split())


def strip_endings(words):
    """Take legal endings off the end of a word list, as often as they repeat ("Foo Ltd. Co.")."""
    changed = True
    while changed and words:
        changed = False
        low = " ".join(w.lower() for w in words)
        for ending in LEGAL_ENDINGS:
            n = len(ending.split())
            if len(words) > n and (low == ending or low.endswith(" " + ending)):
                words = words[:-n]
                changed = True
                break
    return words


def clean(name):
    raw = _squeeze((name or "").replace("\u00a0", " "))
    if not raw:
        return _out("skip", "BLANK")
    text = re.sub(r"\([^)]*\)", " ", raw)            # "(formerly Foo)" and "(UK)" go
    text = re.sub(r"(?<=\w)\.(?=\w)", "", text)        # "S.L." -> "SL", "B.V." -> "BV"
    text = re.sub(r"[,.;:!?\"]+", " ", text)
    text = re.sub(r"\s*&\s*", " & ", text)
    words = strip_endings(_squeeze(text).split(" "))
    clean_name = _squeeze(" ".join(words)).strip(" -&")
    key_words = [w for w in re.sub(r"[^0-9a-z& ]+", " ", clean_name.lower()).split() if w]
    if key_words and key_words[0] == "the" and len(key_words) > 1:
        key_words = key_words[1:]
    key_words = ["and" if w == "&" else w for w in key_words]
    match_key = " ".join(key_words)
    if len(match_key.replace(" ", "")) < 2:
        return _out("review", "WEAK_NAME", clean_name, match_key)
    if all(w in GENERIC for w in key_words):
        return _out("review", "WEAK_NAME", clean_name, match_key)
    return _out("ok", "CLEANED" if clean_name != raw else "OK", clean_name, match_key)


def handler(context):
    try:
        return clean(_get(context, "name"))
    except Exception as e:  # a function answers with a value; it never fails its caller's run
        return _out("error", "STEP_FAILED", "", type(e).__name__)

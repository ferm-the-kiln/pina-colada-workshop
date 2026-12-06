"""FUNCTION: Title check. Does the new title still buy?

This file is the Clay code step, word for word. Clay runs `handler(context)`.
The tests run the same file with a fake context. Code only: 0 credits.

The play hands in the word lists from decisions/champion.toml: buyer_words and exclude_words,
each a comma list. Words match as whole words, any case; a hyphen counts as a space.

Rules, first match wins:
  blank title                   -> review NO_TITLE
  holds an exclude word         -> out    TITLE_EXCLUDED
  holds a buyer word            -> pass   BUYER_TITLE
  anything else                 -> out    NOT_BUYER
"""
import re


def _get(context, name):
    try:
        value = context.get_input(name)
    except Exception:
        value = None
    return "" if value is None else str(value).strip()


def _out(status, reason, matched=""):
    return {"status": status, "reason": reason, "matched": matched}


def norm(text):
    return " ".join(re.sub(r"[^\w&]+", " ", (text or "").lower()).split())


def has_words(text, phrase):
    p = norm(phrase)
    return bool(p) and re.search(r"(?<!\w)" + re.escape(p) + r"(?!\w)", norm(text)) is not None


def split_list(text):
    return [w.strip() for w in re.split(r"[,;\n]", text or "") if w.strip()]


def check(title, buyer_words="", exclude_words=""):
    if not norm(title):
        return _out("review", "NO_TITLE")
    for word in split_list(exclude_words):
        if has_words(title, word):
            return _out("out", "TITLE_EXCLUDED", word)
    for word in split_list(buyer_words):
        if has_words(title, word):
            return _out("pass", "BUYER_TITLE", word)
    return _out("out", "NOT_BUYER")


def handler(context):
    try:
        return check(_get(context, "title"), _get(context, "buyer_words"), _get(context, "exclude_words"))
    except Exception as e:  # a function answers with a value; it never fails its caller's run
        return _out("error", "STEP_FAILED", type(e).__name__)

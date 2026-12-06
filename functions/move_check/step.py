"""FUNCTION: Move check. Is this job change a real, recent move to another company?

This file is the Clay code step, word for word. Clay runs `handler(context)`.
The tests run the same file with a fake context. Code only: 0 credits.

It calls no other function. The play cleans the domains and names first (Clean Domain, Clean
Company Name) and hands in the clean values. The play also hands in the rule values from
decisions/mover.toml: side_role_words, max_move_age_months, min_confidence.

Rules, first match wins:
  no new domain and no new name key                    -> review NO_NEW_COMPANY
  both domains known and equal                         -> out    NO_MOVE
  a domain missing, both name keys known and equal     -> out    NO_MOVE
  a domain missing and a name key missing              -> review NO_COMPANY_KEY
  a side role word in the new title, old job not ended -> out    SIDE_ROLE
  start date blank or unreadable                       -> review NO_START_DATE
  start date more than max_move_age_months ago         -> out    OLD_MOVE   (exactly that many is in)
  confidence blank, not a number, or below the floor   -> review LOW_CONFIDENCE
  anything else                                        -> pass   MOVED

Dates: "2026-09-01", "2026-09" (the 1st) and "Sep 2026" (the 1st). as_of is the run date; blank
means today.
"""
import re
import time

MONTHS = {m: i + 1 for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}


def _get(context, name):
    try:
        value = context.get_input(name)
    except Exception:
        value = None
    return "" if value is None else str(value).strip()


def _out(status, reason, detail=""):
    return {"status": status, "reason": reason, "detail": detail}


def parse_date(text):
    """(year, month, day) or None."""
    t = (text or "").strip().lower()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})(?:-(\d{1,2}))?", t)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3) or 1)
    else:
        m = re.fullmatch(r"([a-z]{3})[a-z]*\.?\s+(\d{4})", t)
        if not m or m.group(1) not in MONTHS:
            return None
        y, mo, d = int(m.group(2)), MONTHS[m.group(1)], 1
    if not (1 <= mo <= 12 and 1 <= d <= 31):
        return None
    return (y, mo, d)


def months_back(day, months):
    """The same day `months` months before `day`, held to the last day of a short month."""
    y, mo, d = day
    total = y * 12 + (mo - 1) - months
    y2, mo2 = total // 12, total % 12 + 1
    last = [31, 29 if (y2 % 4 == 0 and (y2 % 100 != 0 or y2 % 400 == 0)) else 28,
            31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mo2 - 1]
    return (y2, mo2, min(d, last))


def words_in(text, phrase):
    norm = lambda s: " ".join(re.sub(r"[^0-9a-z]+", " ", s.lower()).split())
    return re.search(r"(?<![0-9a-z])" + re.escape(norm(phrase)) + r"(?![0-9a-z])", norm(text)) is not None


def split_list(text):
    return [w.strip() for w in re.split(r"[,;\n]", text or "") if w.strip()]


def check(old_domain, new_domain, old_name_key, new_name_key, new_title, old_job_end_date, start_date,
          confidence, as_of="", side_role_words="", max_move_age_months="12", min_confidence="90"):
    if not new_domain and not new_name_key:
        return _out("review", "NO_NEW_COMPANY")
    if old_domain and new_domain:
        if old_domain == new_domain:
            return _out("out", "NO_MOVE", "same domain")
    elif old_name_key and new_name_key:
        if old_name_key == new_name_key:
            return _out("out", "NO_MOVE", "same name")
    else:
        return _out("review", "NO_COMPANY_KEY")
    if not old_job_end_date:
        for word in split_list(side_role_words):
            if words_in(new_title, word):
                return _out("out", "SIDE_ROLE", word)
    start = parse_date(start_date)
    if start is None:
        return _out("review", "NO_START_DATE")
    today = parse_date(as_of) or tuple(time.gmtime()[:3])
    try:
        age = int(float(max_move_age_months or 12))
    except (TypeError, ValueError, OverflowError):
        return _out("review", "BAD_SETTING", "max_move_age_months is not a number")
    if not 1 <= age <= 120:
        return _out("review", "BAD_SETTING", "max_move_age_months is not 1 to 120")
    if start < months_back(today, age):
        return _out("out", "OLD_MOVE", "%04d-%02d-%02d" % start)
    try:
        conf = float(confidence)
    except (TypeError, ValueError):
        return _out("review", "LOW_CONFIDENCE", "no number")
    if not 0 <= conf <= 100:  # also catches NaN, which no comparison passes
        return _out("review", "LOW_CONFIDENCE", "not 0 to 100")
    if conf < float(min_confidence or 90):
        return _out("review", "LOW_CONFIDENCE", str(confidence))
    return _out("pass", "MOVED")


INPUTS = ["old_domain", "new_domain", "old_name_key", "new_name_key", "new_title", "old_job_end_date",
          "start_date", "confidence", "as_of", "side_role_words", "max_move_age_months", "min_confidence"]


def handler(context):
    try:
        return check(*[_get(context, n) for n in INPUTS])
    except Exception as e:  # a function answers with a value; it never fails its caller's run
        return _out("error", "STEP_FAILED", type(e).__name__)

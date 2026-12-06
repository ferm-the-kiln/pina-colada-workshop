"""FUNCTION: Clean LinkedIn URL. One profile or company page URL in one fixed form, plus its kind.

This file is the Clay code step, word for word. Clay runs `handler(context)`.
The tests run the same file with a fake context. Code only: 0 credits.

Inputs: url, and host (optional). Blank host means linkedin.com. The workshop's made up rows use
the host linkedin.example, so no sample URL can point at a real person.

Out: clean_url "https://www.<host>/in/<slug>" or ".../company/<slug>", kind person or company, slug.

Rules, first match wins:
  blank url                                  -> skip   BLANK
  the host is not the LinkedIn host          -> review NOT_LINKEDIN
  a Sales Navigator or Recruiter link        -> review SALES_LINK
  an old /pub/ profile link                  -> review OLD_FORMAT
  no /in/<slug> and no /company/<slug>       -> review NOT_A_PROFILE
  a person profile                           -> ok     PERSON
  a company page                             -> ok     COMPANY
"""
import re

DEFAULT_HOST = "linkedin.com"


def _get(context, name):
    try:
        value = context.get_input(name)
    except Exception:
        value = None
    return "" if value is None else str(value).strip()


def _out(status, reason, clean_url="", kind="", slug=""):
    return {"status": status, "reason": reason, "clean_url": clean_url, "kind": kind, "slug": slug}


def _unquote(text):
    """Percent codes to text (ASCII safe; no urllib in the Clay sandbox)."""
    def one(m):
        try:
            return bytes([int(m.group(1), 16)]).decode("latin-1")
        except ValueError:
            return m.group(0)
    return re.sub(r"%([0-9a-fA-F]{2})", one, text)


def clean(url, host=""):
    url = (url or "").strip()
    want = (host or DEFAULT_HOST).strip().lower()
    if not url:
        return _out("skip", "BLANK")
    v = re.sub(r"^[a-z][a-z0-9+.-]*://", "", url.lower())
    got_host, _, path = v.partition("/")
    got_host = got_host.split(":")[0].strip(".")
    if not (got_host == want or got_host.endswith("." + want)):
        return _out("review", "NOT_LINKEDIN")
    path = re.split(r"[?#]", path, maxsplit=1)[0]
    raw = [p for p in path.split("/") if p]
    parts = [_unquote(p) for p in raw]
    if parts and parts[0] in ("sales", "talent", "recruiter"):
        return _out("review", "SALES_LINK")
    if parts and parts[0] == "pub":
        return _out("review", "OLD_FORMAT")
    # the slug keeps its percent codes (LinkedIn writes an accented slug that way)
    if len(parts) >= 2 and parts[0] in ("in", "company") and re.fullmatch(r"(?:[\w\-.]|%[0-9a-f]{2}){2,100}", raw[1]):
        kind = "person" if parts[0] == "in" else "company"
        slug = raw[1].strip(".")
        return _out("ok", kind.upper(), "https://www.%s/%s/%s" % (want, parts[0], slug), kind, slug)
    return _out("review", "NOT_A_PROFILE")


def handler(context):
    try:
        return clean(_get(context, "url"), _get(context, "host"))
    except Exception as e:  # a function answers with a value; it never fails its caller's run
        return _out("error", "STEP_FAILED", "", type(e).__name__)

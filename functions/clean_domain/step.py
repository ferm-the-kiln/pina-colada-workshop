"""FUNCTION: Clean Domain. The root domain of one website, domain or email value.

This file is the Clay code step, word for word. Clay runs `handler(context)`.
The tests run the same file with a fake context. Code only: 0 credits.

Rules, first match wins:
  blank value                              -> skip   BLANK
  a consumer mail host, email or bare      -> skip   CONSUMER_MAIL
  not a host name                          -> review NOT_A_DOMAIN
  a shared host (a site on someone's host) -> review SHARED_HOST
  a government host                        -> ok     GOV_KEPT       (kept whole)
  a sub domain                             -> ok     SUBDOMAIN_CUT  (cut to the root)
  anything else                            -> ok     OK
"""
import re

# Two label endings: "shop.example.co.uk" keeps three labels. A short list; add yours.
TWO_LABEL_SUFFIXES = frozenset([
    "co.uk", "org.uk", "ac.uk", "gov.uk", "ltd.uk", "plc.uk", "me.uk",
    "com.au", "net.au", "org.au", "gov.au", "edu.au",
    "co.nz", "org.nz", "govt.nz",
    "com.br", "net.br", "gov.br", "com.mx", "gob.mx", "com.ar", "gob.ar",
    "co.jp", "or.jp", "go.jp", "co.kr", "or.kr", "go.kr",
    "co.in", "net.in", "org.in", "gov.in",
    "com.cn", "net.cn", "gov.cn", "com.hk", "com.sg", "gov.sg", "com.tw",
    "co.za", "org.za", "gov.za", "com.tr", "gov.tr", "co.il", "gov.il",
    "com.es", "gob.es", "com.pt", "com.pl", "com.ua",
])

# People's mail, never a company's domain.
CONSUMER_MAIL = frozenset([
    "gmail.com", "googlemail.com", "yahoo.com", "yahoo.co.uk", "hotmail.com", "hotmail.co.uk",
    "outlook.com", "live.com", "msn.com", "icloud.com", "me.com", "mac.com", "aol.com",
    "proton.me", "protonmail.com", "gmx.com", "gmx.de", "web.de", "mail.com", "yandex.com",
    "zoho.com", "fastmail.com", "hey.com", "qq.com", "163.com",
])

# Hosts where many companies share one root: the root says nothing about the company.
SHARED_HOSTS = frozenset([
    "wixsite.com", "squarespace.com", "wordpress.com", "blogspot.com", "github.io", "gitlab.io",
    "netlify.app", "vercel.app", "herokuapp.com", "webflow.io", "carrd.co", "linktr.ee",
    "sites.google.com", "notion.site", "shopify.com", "myshopify.com",
    "linkedin.com", "facebook.com", "instagram.com", "x.com", "twitter.com", "youtube.com",
])

HOST = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+")
EMAIL = re.compile(r"[^\s@<>()]+@([^\s@<>()]+)")


def _get(context, name):
    try:
        value = context.get_input(name)
    except Exception:
        value = None
    return "" if value is None else str(value).strip()


def _out(status, reason, clean_domain="", kind=""):
    return {"status": status, "reason": reason, "clean_domain": clean_domain, "kind": kind}


def host_of(value):
    """The lower case host of a URL or a bare domain: no scheme, no www, no path, no port."""
    v = value.strip().lower()
    v = re.sub(r"^[a-z][a-z0-9+.-]*://", "", v)
    v = re.split(r"[/?#\s]", v, maxsplit=1)[0]
    v = v.split("@")[-1].split(":")[0].strip(".")
    if v.startswith("www."):
        v = v[4:]
    return v


def root_of(host):
    labels = host.split(".")
    keep = 3 if ".".join(labels[-2:]) in TWO_LABEL_SUFFIXES else 2
    return ".".join(labels[-keep:])


def is_government(host):
    labels = host.split(".")
    if labels[-1] in ("gov", "mil"):
        return True
    if len(labels) >= 2 and labels[-2] in ("gov", "gob", "govt", "go", "gouv"):
        return True
    return host.endswith(".gc.ca") or host.endswith(".europa.eu")


def is_shared(host):
    return any(host == s or host.endswith("." + s) for s in SHARED_HOSTS)


def clean(value):
    value = (value or "").strip()
    if not value:
        return _out("skip", "BLANK")
    kind = "website"
    m = EMAIL.fullmatch(value)
    if m:
        kind = "email"
        host = host_of(m.group(1))
    else:
        host = host_of(value)
    if root_of(host) in CONSUMER_MAIL or host in CONSUMER_MAIL:  # a mail host is no company
        return _out("skip", "CONSUMER_MAIL", "", kind)
    if not HOST.fullmatch(host) or len(host) > 253 or re.fullmatch(r"[\d.]+", host):  # an IP is no domain
        return _out("review", "NOT_A_DOMAIN", "", kind)
    if is_shared(host):
        return _out("review", "SHARED_HOST", "", kind)
    if is_government(host):
        return _out("ok", "GOV_KEPT", host, kind)
    root = root_of(host)
    if root != host:
        return _out("ok", "SUBDOMAIN_CUT", root, kind)
    return _out("ok", "OK", host, kind)


def handler(context):
    try:
        return clean(_get(context, "value"))
    except Exception as e:  # a function answers with a value; it never fails its caller's run
        return _out("error", "STEP_FAILED", "", type(e).__name__)

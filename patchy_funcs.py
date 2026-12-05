"""مولّد تلقائياً — مكتبة patchy لـ APL.

مكتبة patchy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية patchy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATCHY_FUNCS = {
    "باتشي_ابي_باتش": "patchy.api.patch",
    "باتشي_ابي_تيمب_باتش": "patchy.api.temp_patch",
    "باتشي_ابي_ريبلاك": "patchy.api.replace",
    "باتشي_ابي_ونباتش": "patchy.api.unpatch",
    "باتشي_ذاكرة_مؤقتة_باتشينج_ذاكرة_مؤقتة": "patchy.cache.PatchingCache",
    "باتشي_ذاكرة_مؤقتة_باتشينج_ذاكرة_مؤقتة_امسح": "patchy.cache.PatchingCache.clear",
    "باتشي_ذاكرة_مؤقتة_باتشينج_ذاكرة_مؤقتة_ريتريف": "patchy.cache.PatchingCache.retrieve",
    "باتشي_ذاكرة_مؤقتة_باتشينج_ذاكرة_مؤقتة_ستور": "patchy.cache.PatchingCache.store",
}

PATCHY_CONSTS = {
    "باتشي_ابي_فيتور_MASK": "patchy.api.FEATURE_MASK",
}

IMPORT_MODULES = ['patchy', 'patchy.api', 'patchy.cache']
IMPORT_CHECK = r"(?<![\w.])(?:patchy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATCHY_HELP = [
    "# patchy - مكتبة patchy للغة APL",
]

_PATCHY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _patchy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATCHY_CONSTS:
        return PATCHY_CONSTS[word]
    if word in PATCHY_FUNCS:
        return PATCHY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATCHY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATCHY_TOKEN.sub(_patchy_replace, text)

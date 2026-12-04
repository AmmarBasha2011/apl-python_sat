"""مولّد تلقائياً — مكتبة python_sat لـ APL.

مكتبة pycard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_SAT_FUNCS = {
    "بيكارد_خطأ": "pycard.error",
    "بيكارد_يتوت_جديد": "pycard.itot_new",
    "بيكارد_يتوت_ديل": "pycard.itot_del",
    "بيكارد_يتوت_مرج": "pycard.itot_mrg",
    "بيكارد_يتوت_يكست": "pycard.itot_ext",
    "بيكارد_يتوت_ينك": "pycard.itot_inc",
    "بيكارد_يسيق_جديد": "pycard.iseq_new",
    "بيكارد_يسيق_جلب": "pycard.iseq_get",
    "بيكارد_يسيق_ديل": "pycard.iseq_del",
    "بيكارد_يسيق_ينك": "pycard.iseq_inc",
    "بيكارد_ينكود_اتليست": "pycard.encode_atleast",
    "بيكارد_ينكود_اتموست": "pycard.encode_atmost",
}

PYTHON_SAT_CONSTS = {
}

IMPORT_MODULES = ['pycard']
IMPORT_CHECK = r"(?<![\w.])(?:pycard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_SAT_HELP = [
    "# python_sat - مكتبة pycard للغة APL",
]

_PYTHON_SAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_sat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_SAT_CONSTS:
        return PYTHON_SAT_CONSTS[word]
    if word in PYTHON_SAT_FUNCS:
        return PYTHON_SAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_SAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_SAT_TOKEN.sub(_python_sat_replace, text)

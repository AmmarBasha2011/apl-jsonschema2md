"""مولّد تلقائياً — مكتبة jsonschema2md لـ APL.

مكتبة jsonschema2md للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonschema2md، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONSCHEMA2MD_FUNCS = {
    "جسونستشيما_2_مد_بارسير": "jsonschema2md.Parser",
    "جسونستشيما_2_مد_بارسير_بارس_ستشيما": "jsonschema2md.Parser.parse_schema",
    "جسونستشيما_2_مد_بارسير_بارس_ملف": "jsonschema2md.Parser.parse_file",
    "جسونستشيما_2_مد_ت": "jsonschema2md.t",
    "جسونستشيما_2_مد_جلب_لوكاليس": "jsonschema2md.get_locales",
    "جسونستشيما_2_مد_مين": "jsonschema2md.main",
    "جسونستشيما_2_مد_نورماليز_ملف_اسم": "jsonschema2md.normalize_file_name",
}

JSONSCHEMA2MD_CONSTS = {
}

IMPORT_MODULES = ['jsonschema2md']
IMPORT_CHECK = r"(?<![\w.])(?:jsonschema2md)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONSCHEMA2MD_HELP = [
    "# jsonschema2md - مكتبة jsonschema2md للغة APL",
]

_JSONSCHEMA2MD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonschema2md_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONSCHEMA2MD_CONSTS:
        return JSONSCHEMA2MD_CONSTS[word]
    if word in JSONSCHEMA2MD_FUNCS:
        return JSONSCHEMA2MD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONSCHEMA2MD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONSCHEMA2MD_TOKEN.sub(_jsonschema2md_replace, text)

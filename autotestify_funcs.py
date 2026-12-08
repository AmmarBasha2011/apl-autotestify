"""مولّد تلقائياً — مكتبة autotestify لـ APL.

مكتبة autotestify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية autotestify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOTESTIFY_FUNCS = {
    "اوتوتيستيفي_اوتوتيست": "autotestify.autotest",
    "اوتوتيستيفي_جينيراتور_جلب_دومي_قيمة": "autotestify.generator.get_dummy_value",
    "اوتوتيستيفي_جينيراتور_جلب_مزخرف_اسم": "autotestify.generator.get_decorator_name",
    "اوتوتيستيفي_جينيراتور_جينيرات_تيستس": "autotestify.generator.generate_tests",
    "اوتوتيستيفي_جينيراتور_يكستراكت_اوتوتيست_فونكتيونس": "autotestify.generator.extract_autotest_functions",
    "اوتوتيستيفي_كلي_مين": "autotestify.cli.main",
}

AUTOTESTIFY_CONSTS = {
}

IMPORT_MODULES = ['autotestify', 'autotestify.cli', 'autotestify.generator']
IMPORT_CHECK = r"(?<![\w.])(?:autotestify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOTESTIFY_HELP = [
    "# autotestify - مكتبة autotestify للغة APL",
]

_AUTOTESTIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _autotestify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOTESTIFY_CONSTS:
        return AUTOTESTIFY_CONSTS[word]
    if word in AUTOTESTIFY_FUNCS:
        return AUTOTESTIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOTESTIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOTESTIFY_TOKEN.sub(_autotestify_replace, text)

"""مولّد تلقائياً — مكتبة venusian لـ APL.

مكتبة venusian للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية venusian، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VENUSIAN_FUNCS = {
    "فينوسيان_اتاتش": "venusian.attach",
    "فينوسيان_اتاتش_معلومات": "venusian.AttachInfo",
    "فينوسيان_ادفيك_جلب_فرام_معلومات": "venusian.advice.getFrameInfo",
    "فينوسيان_سكانير": "venusian.Scanner",
    "فينوسيان_سكانير_سكان": "venusian.Scanner.scan",
    "فينوسيان_كاتيجوريس": "venusian.Categories",
    "فينوسيان_كاتيجوريس_اتاتشيد_إلى": "venusian.Categories.attached_to",
    "فينوسيان_كومبات_كومبات_جد_لودير": "venusian.compat.compat_find_loader",
    "فينوسيان_ليفت": "venusian.lift",
    "فينوسيان_والك_باكاجيس": "venusian.walk_packages",
    "فينوسيان_ونليليفتيدفروم": "venusian.onlyliftedfrom",
}

VENUSIAN_CONSTS = {
    "فينوسيان_اتاتش_ATTR": "venusian.ATTACH_ATTR",
    "فينوسيان_ليفتونلي_ATTR": "venusian.LIFTONLY_ATTR",
}

IMPORT_MODULES = ['venusian', 'venusian.advice', 'venusian.compat']
IMPORT_CHECK = r"(?<![\w.])(?:venusian)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VENUSIAN_HELP = [
    "# venusian - مكتبة venusian للغة APL",
]

_VENUSIAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _venusian_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VENUSIAN_CONSTS:
        return VENUSIAN_CONSTS[word]
    if word in VENUSIAN_FUNCS:
        return VENUSIAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VENUSIAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VENUSIAN_TOKEN.sub(_venusian_replace, text)

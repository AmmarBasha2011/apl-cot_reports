"""مولّد تلقائياً — مكتبة cot_reports لـ APL.

مكتبة cot_reports للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cot_reports، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COT_REPORTS_FUNCS = {
    "كوت_ريبورتس_كوت_ريبورتس_كوت_ديسكريبتيون": "cot_reports.cot_reports.cot_description",
    "كوت_ريبورتس_كوت_ريبورتس_كوت_سنة": "cot_reports.cot_reports.cot_year",
    "كوت_ريبورتس_كوت_ريبورتس_كوت_كل": "cot_reports.cot_reports.cot_all",
    "كوت_ريبورتس_كوت_ريبورتس_كوت_كل_ريبورتس": "cot_reports.cot_reports.cot_all_reports",
    "كوت_ريبورتس_كوت_ريبورتس_كوت_هيست": "cot_reports.cot_reports.cot_hist",
}

COT_REPORTS_CONSTS = {
}

IMPORT_MODULES = ['cot_reports', 'cot_reports.cot_reports']
IMPORT_CHECK = r"(?<![\w.])(?:cot_reports)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COT_REPORTS_HELP = [
    "# cot_reports - مكتبة cot_reports للغة APL",
]

_COT_REPORTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cot_reports_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COT_REPORTS_CONSTS:
        return COT_REPORTS_CONSTS[word]
    if word in COT_REPORTS_FUNCS:
        return COT_REPORTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COT_REPORTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COT_REPORTS_TOKEN.sub(_cot_reports_replace, text)

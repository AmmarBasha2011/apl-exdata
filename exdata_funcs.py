"""مولّد تلقائياً — مكتبة exdata لـ APL.

مكتبة exdata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية exdata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXDATA_FUNCS = {
    "يكسداتا_ستروكت_افتراضي": "exdata.struct.Default",
    "يكسداتا_ستروكت_حجم": "exdata.struct.Size",
    "يكسداتا_ستروكت_حجم_امسح_وفسيت": "exdata.struct.Size.clear_offset",
    "يكسداتا_ستروكت_رو": "exdata.struct.Row",
    "يكسداتا_ستروكت_رو_حجم": "exdata.struct.Row.size",
    "يكسداتا_ستروكت_ريتش_قيمة": "exdata.struct.RichValue",
    "يكسداتا_ستروكت_سيل": "exdata.struct.Cell",
    "يكسداتا_ستروكت_سيل_حجم": "exdata.struct.Cell.size",
    "يكسداتا_ستروكت_شيت": "exdata.struct.Sheet",
    "يكسداتا_ستروكت_فورمات": "exdata.struct.Format",
    "يكسداتا_ستروكت_كولومن": "exdata.struct.Column",
    "يكسداتا_ستروكت_كولومن_حجم": "exdata.struct.Column.size",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير": "exdata.exporter.XlsxExporter",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_رو": "exdata.exporter.XlsxExporter.write_row",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_ريتش": "exdata.exporter.XlsxExporter.write_rich",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_سيل": "exdata.exporter.XlsxExporter.write_cell",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_شيت": "exdata.exporter.XlsxExporter.write_sheet",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_اكتب_كولومن": "exdata.exporter.XlsxExporter.write_column",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_جلب_فورمات": "exdata.exporter.XlsxExporter.get_format",
    "يكسداتا_يكسبورتير_كسلسكس_يكسبورتير_يكسبورت": "exdata.exporter.XlsxExporter.export",
    "يكسداتا_يكسيبتيونس_فورمات_نوت_فاوند_خطأ": "exdata.exceptions.FormatNotFoundError",
}

EXDATA_CONSTS = {
    "يكسداتا_ستروكت_TYPE_تشيكينج": "exdata.struct.TYPE_CHECKING",
}

IMPORT_MODULES = ['exdata', 'exdata.exceptions', 'exdata.exporter', 'exdata.struct']
IMPORT_CHECK = r"(?<![\w.])(?:exdata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXDATA_HELP = [
    "# exdata - مكتبة exdata للغة APL",
]

_EXDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _exdata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXDATA_CONSTS:
        return EXDATA_CONSTS[word]
    if word in EXDATA_FUNCS:
        return EXDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXDATA_TOKEN.sub(_exdata_replace, text)

"""مولّد تلقائياً — مكتبة tellabot لـ APL.

مكتبة tellabot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tellabot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TELLABOT_FUNCS = {
    "تيلابوت_كلي_يتشو_بروجريس": "tellabot.cli.echo_progress",
    "تيلابوت_كلي_يتشو_خطأ": "tellabot.cli.echo_error",
    "تيلابوت_كلي_يتشو_ستيب": "tellabot.cli.echo_step",
    "تيلابوت_كلي_يتشو_سوكسيس": "tellabot.cli.echo_success",
    "تيلابوت_كلي_يتشو_معلومات": "tellabot.cli.echo_info",
    "تيلابوت_كلي_يتشو_هيدير": "tellabot.cli.echo_header",
    "تيلابوت_كلي_يتشو_وارنينج": "tellabot.cli.echo_warning",
    "تيلابوت_وتيلس_انسخ_تيمبلات": "tellabot.utils.copy_template",
    "تيلابوت_وتيلس_ينسور_ديريكتوري_يكسيستس": "tellabot.utils.ensure_directory_exists",
}

TELLABOT_CONSTS = {
}

IMPORT_MODULES = ['tellabot', 'tellabot.cli', 'tellabot.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tellabot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TELLABOT_HELP = [
    "# tellabot - مكتبة tellabot للغة APL",
]

_TELLABOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tellabot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TELLABOT_CONSTS:
        return TELLABOT_CONSTS[word]
    if word in TELLABOT_FUNCS:
        return TELLABOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TELLABOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TELLABOT_TOKEN.sub(_tellabot_replace, text)

"""مولّد تلقائياً — مكتبة pronouncing لـ APL.

مكتبة pronouncing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pronouncing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRONOUNCING_FUNCS = {
    "بروناونسينج_بارس_كمو": "pronouncing.parse_cmu",
    "بروناونسينج_رهيميس": "pronouncing.rhymes",
    "بروناونسينج_رهيمينج_جزء": "pronouncing.rhyming_part",
    "بروناونسينج_ستريسيس": "pronouncing.stresses",
    "بروناونسينج_ستريسيس_فور_كلمة": "pronouncing.stresses_for_word",
    "بروناونسينج_سيرتش": "pronouncing.search",
    "بروناونسينج_سيرتش_ستريسيس": "pronouncing.search_stresses",
    "بروناونسينج_سيلابل_عدد": "pronouncing.syllable_count",
    "بروناونسينج_فونيس_فور_كلمة": "pronouncing.phones_for_word",
    "بروناونسينج_ينيت_كمو": "pronouncing.init_cmu",
}

PRONOUNCING_CONSTS = {
}

IMPORT_MODULES = ['pronouncing']
IMPORT_CHECK = r"(?<![\w.])(?:pronouncing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRONOUNCING_HELP = [
    "# pronouncing - مكتبة pronouncing للغة APL",
]

_PRONOUNCING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pronouncing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRONOUNCING_CONSTS:
        return PRONOUNCING_CONSTS[word]
    if word in PRONOUNCING_FUNCS:
        return PRONOUNCING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRONOUNCING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRONOUNCING_TOKEN.sub(_pronouncing_replace, text)

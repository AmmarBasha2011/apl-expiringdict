"""مولّد تلقائياً — مكتبة expiringdict لـ APL.

مكتبة expiringdict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية expiringdict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXPIRINGDICT_FUNCS = {
    "يكسبيرينجديكت_يكسبيرينج_قاموس": "expiringdict.ExpiringDict",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_اسحب": "expiringdict.ExpiringDict.pop",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_جلب": "expiringdict.ExpiringDict.get",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_عناصر": "expiringdict.ExpiringDict.items",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_عناصر_ويث_تيميستامب": "expiringdict.ExpiringDict.items_with_timestamp",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_فرومكيس": "expiringdict.ExpiringDict.fromkeys",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_فيوفالويس": "expiringdict.ExpiringDict.viewvalues",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_فيوكيس": "expiringdict.ExpiringDict.viewkeys",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_فيويتيمس": "expiringdict.ExpiringDict.viewitems",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_قيم": "expiringdict.ExpiringDict.values",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_مدة_حياة": "expiringdict.ExpiringDict.ttl",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_يتيرفالويس": "expiringdict.ExpiringDict.itervalues",
    "يكسبيرينجديكت_يكسبيرينج_قاموس_يتيريتيمس": "expiringdict.ExpiringDict.iteritems",
}

EXPIRINGDICT_CONSTS = {
}

IMPORT_MODULES = ['expiringdict']
IMPORT_CHECK = r"(?<![\w.])(?:expiringdict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXPIRINGDICT_HELP = [
    "# expiringdict - مكتبة expiringdict للغة APL",
]

_EXPIRINGDICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _expiringdict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXPIRINGDICT_CONSTS:
        return EXPIRINGDICT_CONSTS[word]
    if word in EXPIRINGDICT_FUNCS:
        return EXPIRINGDICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXPIRINGDICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXPIRINGDICT_TOKEN.sub(_expiringdict_replace, text)

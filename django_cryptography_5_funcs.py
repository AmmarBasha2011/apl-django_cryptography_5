"""مولّد تلقائياً — مكتبة django_cryptography_5 لـ APL.

مكتبة django_cryptography للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_cryptography، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_CRYPTOGRAPHY_5_FUNCS = {
    "دجانجو_كريبتوجرافي_تيبينج_DBAPI": "django_cryptography.typing.DBAPI",
    "دجانجو_كريبتوجرافي_تيبينج_DBAPI_بيناري": "django_cryptography.typing.DBAPI.Binary",
    "دجانجو_كريبتوجرافي_تيبينج_داتاباس_غلاف": "django_cryptography.typing.DatabaseWrapper",
    "دجانجو_كريبتوجرافي_تيبينج_سيجنير": "django_cryptography.typing.Signer",
    "دجانجو_كريبتوجرافي_تيبينج_سيجنير_سيجن": "django_cryptography.typing.Signer.sign",
    "دجانجو_كريبتوجرافي_تيبينج_سيجنير_سيجناتور": "django_cryptography.typing.Signer.signature",
    "دجانجو_كريبتوجرافي_تيبينج_سيجنير_ونسيجن": "django_cryptography.typing.Signer.unsign",
    "دجانجو_كريبتوجرافي_تيبينج_سيرياليزير": "django_cryptography.typing.Serializer",
    "دجانجو_كريبتوجرافي_تيبينج_سيرياليزير_دومبس": "django_cryptography.typing.Serializer.dumps",
    "دجانجو_كريبتوجرافي_تيبينج_سيرياليزير_لودس": "django_cryptography.typing.Serializer.loads",
}

DJANGO_CRYPTOGRAPHY_5_CONSTS = {
}

IMPORT_MODULES = ['django_cryptography', 'django_cryptography.typing']
IMPORT_CHECK = r"(?<![\w.])(?:django_cryptography)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_CRYPTOGRAPHY_5_HELP = [
    "# django_cryptography_5 - مكتبة django_cryptography للغة APL",
]

_DJANGO_CRYPTOGRAPHY_5_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_cryptography_5_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_CRYPTOGRAPHY_5_CONSTS:
        return DJANGO_CRYPTOGRAPHY_5_CONSTS[word]
    if word in DJANGO_CRYPTOGRAPHY_5_FUNCS:
        return DJANGO_CRYPTOGRAPHY_5_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_CRYPTOGRAPHY_5_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_CRYPTOGRAPHY_5_TOKEN.sub(_django_cryptography_5_replace, text)

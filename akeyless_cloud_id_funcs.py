"""مولّد تلقائياً — مكتبة akeyless_cloud_id لـ APL.

مكتبة akeyless_cloud_id للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية akeyless_cloud_id، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AKEYLESS_CLOUD_ID_FUNCS = {
    "اكيليس_كلاود_يد_كلاود_يد_جلب_سيجناتور_مفتاح": "akeyless_cloud_id.cloud_id.getSignatureKey",
    "اكيليس_كلاود_يد_كلاود_يد_سيجن": "akeyless_cloud_id.cloud_id.sign",
    "اكيليس_كلاود_يد_كلاود_يد_كلاود_يد": "akeyless_cloud_id.cloud_id.CloudId",
    "اكيليس_كلاود_يد_كلاود_يد_كلاود_يد_جينيرات": "akeyless_cloud_id.cloud_id.CloudId.generate",
    "اكيليس_كلاود_يد_كلاود_يد_كلاود_يد_جينيرات_ازور": "akeyless_cloud_id.cloud_id.CloudId.generateAzure",
    "اكيليس_كلاود_يد_كلاود_يد_كلاود_يد_جينيرات_اليبابا": "akeyless_cloud_id.cloud_id.CloudId.generateAlibaba",
    "اكيليس_كلاود_يد_كلاود_يد_كلاود_يد_جينيرات_جكب": "akeyless_cloud_id.cloud_id.CloudId.generateGcp",
}

AKEYLESS_CLOUD_ID_CONSTS = {
}

IMPORT_MODULES = ['akeyless_cloud_id', 'akeyless_cloud_id.cloud_id']
IMPORT_CHECK = r"(?<![\w.])(?:akeyless_cloud_id)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AKEYLESS_CLOUD_ID_HELP = [
    "# akeyless_cloud_id - مكتبة akeyless_cloud_id للغة APL",
]

_AKEYLESS_CLOUD_ID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _akeyless_cloud_id_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AKEYLESS_CLOUD_ID_CONSTS:
        return AKEYLESS_CLOUD_ID_CONSTS[word]
    if word in AKEYLESS_CLOUD_ID_FUNCS:
        return AKEYLESS_CLOUD_ID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AKEYLESS_CLOUD_ID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AKEYLESS_CLOUD_ID_TOKEN.sub(_akeyless_cloud_id_replace, text)

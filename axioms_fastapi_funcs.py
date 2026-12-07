"""مولّد تلقائياً — مكتبة axioms_fastapi لـ APL.

مكتبة axioms_fastapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية axioms_fastapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AXIOMS_FASTAPI_FUNCS = {
    "اكسيومس_فاستابي_إعداد_اكسيومس_إعداد": "axioms_fastapi.config.AxiomsConfig",
    "اكسيومس_فاستابي_إعداد_جلب_إعداد": "axioms_fastapi.config.get_config",
    "اكسيومس_فاستابي_إعداد_ضبط_إعداد": "axioms_fastapi.config.set_config",
    "اكسيومس_فاستابي_إعداد_ينيت_اكسيومس": "axioms_fastapi.config.init_axioms",
    "اكسيومس_فاستابي_خطأ_اكسيومس_HTTP_استثناء": "axioms_fastapi.error.AxiomsHTTPException",
    "اكسيومس_فاستابي_خطأ_اكسيومس_خطأ": "axioms_fastapi.error.AxiomsError",
    "اكسيومس_فاستابي_خطأ_ريجيستير_اكسيومس_استثناء_هاندلير": "axioms_fastapi.error.register_axioms_exception_handler",
    "اكسيومس_فاستابي_ديبيندينسيس_تشيك_وبجيكت_ونيرشيب": "axioms_fastapi.dependencies.check_object_ownership",
    "اكسيومس_فاستابي_ديبيندينسيس_ريكوير_اوث": "axioms_fastapi.dependencies.require_auth",
    "اكسيومس_فاستابي_ديبيندينسيس_ريكوير_بيرميسيونس": "axioms_fastapi.dependencies.require_permissions",
    "اكسيومس_فاستابي_ديبيندينسيس_ريكوير_روليس": "axioms_fastapi.dependencies.require_roles",
    "اكسيومس_فاستابي_ديبيندينسيس_ريكوير_سكوبيس": "axioms_fastapi.dependencies.require_scopes",
    "اكسيومس_فاستابي_ميدليوار_اكسيس_توكين_ميدليوار": "axioms_fastapi.middleware.AccessTokenMiddleware",
    "اكسيومس_فاستابي_ميدليوار_اكسيس_توكين_ميدليوار_ديسباتش": "axioms_fastapi.middleware.AccessTokenMiddleware.dispatch",
    "اكسيومس_فاستابي_هيلبير_تشيك_بيرميسيونس": "axioms_fastapi.helper.check_permissions",
    "اكسيومس_فاستابي_هيلبير_تشيك_توكين_فاليديتي": "axioms_fastapi.helper.check_token_validity",
    "اكسيومس_فاستابي_هيلبير_تشيك_روليس": "axioms_fastapi.helper.check_roles",
    "اكسيومس_فاستابي_هيلبير_تشيك_سكوبيس": "axioms_fastapi.helper.check_scopes",
    "اكسيومس_فاستابي_هيلبير_جلب_جوكس_ورل": "axioms_fastapi.helper.get_jwks_url",
    "اكسيومس_فاستابي_هيلبير_جلب_كليم_فروم_توكين": "axioms_fastapi.helper.get_claim_from_token",
    "اكسيومس_فاستابي_هيلبير_جلب_كليم_ناميس": "axioms_fastapi.helper.get_claim_names",
    "اكسيومس_فاستابي_هيلبير_جلب_مفتاح_فروم_جوكس_جسون": "axioms_fastapi.helper.get_key_from_jwks_json",
    "اكسيومس_فاستابي_هيلبير_جلب_يكسبيكتيد_يسوير": "axioms_fastapi.helper.get_expected_issuer",
    "اكسيومس_فاستابي_هيلبير_ذاكرة_مؤقتة_فيتشير": "axioms_fastapi.helper.CacheFetcher",
    "اكسيومس_فاستابي_هيلبير_ذاكرة_مؤقتة_فيتشير_فيتش": "axioms_fastapi.helper.CacheFetcher.fetch",
    "اكسيومس_فاستابي_هيلبير_سيمبل_ذاكرة_مؤقتة": "axioms_fastapi.helper.SimpleCache",
    "اكسيومس_فاستابي_هيلبير_سيمبل_ذاكرة_مؤقتة_جلب": "axioms_fastapi.helper.SimpleCache.get",
    "اكسيومس_فاستابي_هيلبير_سيمبل_ذاكرة_مؤقتة_ضبط": "axioms_fastapi.helper.SimpleCache.set",
    "اكسيومس_فاستابي_هيلبير_يملك_بيرير_توكين": "axioms_fastapi.helper.has_bearer_token",
    "اكسيومس_فاستابي_هيلبير_يملك_فاليد_توكين": "axioms_fastapi.helper.has_valid_token",
}

AXIOMS_FASTAPI_CONSTS = {
}

IMPORT_MODULES = ['axioms_fastapi', 'axioms_fastapi.config', 'axioms_fastapi.dependencies', 'axioms_fastapi.error', 'axioms_fastapi.helper', 'axioms_fastapi.middleware']
IMPORT_CHECK = r"(?<![\w.])(?:axioms_fastapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AXIOMS_FASTAPI_HELP = [
    "# axioms_fastapi - مكتبة axioms_fastapi للغة APL",
]

_AXIOMS_FASTAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _axioms_fastapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AXIOMS_FASTAPI_CONSTS:
        return AXIOMS_FASTAPI_CONSTS[word]
    if word in AXIOMS_FASTAPI_FUNCS:
        return AXIOMS_FASTAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AXIOMS_FASTAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AXIOMS_FASTAPI_TOKEN.sub(_axioms_fastapi_replace, text)

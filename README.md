# مكتبة axioms_fastapi للغة APL

مكتبة axioms_fastapi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `axioms_fastapi`.

## التثبيت

```
عمار مكتبة تحميل axioms_fastapi
```

أو من داخل مشروعك:

```apl
استورد axioms_fastapi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `axioms_fastapi`، فلازم تكون متسطبة:

```
pip install axioms-fastapi
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 30، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكسيومس_فاستابي_إعداد_اكسيومس_إعداد` | `axioms_fastapi.config.AxiomsConfig` | دالة |
| `اكسيومس_فاستابي_إعداد_جلب_إعداد` | `axioms_fastapi.config.get_config` | دالة |
| `اكسيومس_فاستابي_إعداد_ضبط_إعداد` | `axioms_fastapi.config.set_config` | دالة |
| `اكسيومس_فاستابي_إعداد_ينيت_اكسيومس` | `axioms_fastapi.config.init_axioms` | دالة |
| `اكسيومس_فاستابي_خطأ_اكسيومس_HTTP_استثناء` | `axioms_fastapi.error.AxiomsHTTPException` | دالة |
| `اكسيومس_فاستابي_خطأ_اكسيومس_خطأ` | `axioms_fastapi.error.AxiomsError` | دالة |
| `اكسيومس_فاستابي_خطأ_ريجيستير_اكسيومس_استثناء_هاندلير` | `axioms_fastapi.error.register_axioms_exception_handler` | دالة |
| `اكسيومس_فاستابي_ديبيندينسيس_تشيك_وبجيكت_ونيرشيب` | `axioms_fastapi.dependencies.check_object_ownership` | دالة |
| `اكسيومس_فاستابي_ديبيندينسيس_ريكوير_اوث` | `axioms_fastapi.dependencies.require_auth` | دالة |
| `اكسيومس_فاستابي_ديبيندينسيس_ريكوير_بيرميسيونس` | `axioms_fastapi.dependencies.require_permissions` | دالة |
| `اكسيومس_فاستابي_ديبيندينسيس_ريكوير_روليس` | `axioms_fastapi.dependencies.require_roles` | دالة |
| `اكسيومس_فاستابي_ديبيندينسيس_ريكوير_سكوبيس` | `axioms_fastapi.dependencies.require_scopes` | دالة |
| `اكسيومس_فاستابي_ميدليوار_اكسيس_توكين_ميدليوار` | `axioms_fastapi.middleware.AccessTokenMiddleware` | دالة |
| `اكسيومس_فاستابي_ميدليوار_اكسيس_توكين_ميدليوار_ديسباتش` | `axioms_fastapi.middleware.AccessTokenMiddleware.dispatch` | دالة |
| `اكسيومس_فاستابي_هيلبير_تشيك_بيرميسيونس` | `axioms_fastapi.helper.check_permissions` | دالة |
| `اكسيومس_فاستابي_هيلبير_تشيك_توكين_فاليديتي` | `axioms_fastapi.helper.check_token_validity` | دالة |
| `اكسيومس_فاستابي_هيلبير_تشيك_روليس` | `axioms_fastapi.helper.check_roles` | دالة |
| `اكسيومس_فاستابي_هيلبير_تشيك_سكوبيس` | `axioms_fastapi.helper.check_scopes` | دالة |
| `اكسيومس_فاستابي_هيلبير_جلب_جوكس_ورل` | `axioms_fastapi.helper.get_jwks_url` | دالة |
| `اكسيومس_فاستابي_هيلبير_جلب_كليم_فروم_توكين` | `axioms_fastapi.helper.get_claim_from_token` | دالة |
| `اكسيومس_فاستابي_هيلبير_جلب_كليم_ناميس` | `axioms_fastapi.helper.get_claim_names` | دالة |
| `اكسيومس_فاستابي_هيلبير_جلب_مفتاح_فروم_جوكس_جسون` | `axioms_fastapi.helper.get_key_from_jwks_json` | دالة |
| `اكسيومس_فاستابي_هيلبير_جلب_يكسبيكتيد_يسوير` | `axioms_fastapi.helper.get_expected_issuer` | دالة |
| `اكسيومس_فاستابي_هيلبير_ذاكرة_مؤقتة_فيتشير` | `axioms_fastapi.helper.CacheFetcher` | دالة |
| `اكسيومس_فاستابي_هيلبير_ذاكرة_مؤقتة_فيتشير_فيتش` | `axioms_fastapi.helper.CacheFetcher.fetch` | دالة |
| `اكسيومس_فاستابي_هيلبير_سيمبل_ذاكرة_مؤقتة` | `axioms_fastapi.helper.SimpleCache` | دالة |
| `اكسيومس_فاستابي_هيلبير_سيمبل_ذاكرة_مؤقتة_جلب` | `axioms_fastapi.helper.SimpleCache.get` | دالة |
| `اكسيومس_فاستابي_هيلبير_سيمبل_ذاكرة_مؤقتة_ضبط` | `axioms_fastapi.helper.SimpleCache.set` | دالة |
| `اكسيومس_فاستابي_هيلبير_يملك_بيرير_توكين` | `axioms_fastapi.helper.has_bearer_token` | دالة |
| `اكسيومس_فاستابي_هيلبير_يملك_فاليد_توكين` | `axioms_fastapi.helper.has_valid_token` | دالة |

Last updated: 2026-12-08

# مكتبة semanticapi_cli للغة APL

مكتبة semanticapi_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `semanticapi_cli`.

## التثبيت

```
عمار مكتبة تحميل semanticapi_cli
```

أو من داخل مشروعك:

```apl
استورد semanticapi_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `semanticapi_cli`، فلازم تكون متسطبة:

```
pip install semanticapi-cli
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 49، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمانتيكابي_كلي_إعداد_امسح_إعداد` | `semanticapi_cli.config.clear_config` | دالة |
| `سيمانتيكابي_كلي_إعداد_جلب_أساس_ورل` | `semanticapi_cli.config.get_base_url` | دالة |
| `سيمانتيكابي_كلي_إعداد_جلب_ابي_مفتاح` | `semanticapi_cli.config.get_api_key` | دالة |
| `سيمانتيكابي_كلي_إعداد_حمّل_إعداد` | `semanticapi_cli.config.load_config` | دالة |
| `سيمانتيكابي_كلي_إعداد_ساف_إعداد` | `semanticapi_cli.config.save_config` | دالة |
| `سيمانتيكابي_كلي_إعداد_ضبط_أساس_ورل` | `semanticapi_cli.config.set_base_url` | دالة |
| `سيمانتيكابي_كلي_إعداد_ضبط_ابي_مفتاح` | `semanticapi_cli.config.set_api_key` | دالة |
| `سيمانتيكابي_كلي_إعداد_ينسور_إعداد_دير` | `semanticapi_cli.config.ensure_config_dir` | دالة |
| `سيمانتيكابي_كلي_ابي_API_خطأ` | `semanticapi_cli.api.APIError` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت` | `semanticapi_cli.api.APIClient` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_اجينتيك` | `semanticapi_cli.api.APIClient.agentic` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_بريفليغت` | `semanticapi_cli.api.APIClient.preflight` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_ديسكوفير` | `semanticapi_cli.api.APIClient.discover` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_ديسكوفير_ورل` | `semanticapi_cli.api.APIClient.discover_url` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_سيرتش` | `semanticapi_cli.api.APIClient.search` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_كاتالوج` | `semanticapi_cli.api.APIClient.catalog` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_كاتالوج_إحصاءات` | `semanticapi_cli.api.APIClient.catalog_stats` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_كويري` | `semanticapi_cli.api.APIClient.query` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_كويري_باتش` | `semanticapi_cli.api.APIClient.query_batch` | دالة |
| `سيمانتيكابي_كلي_ابي_API_كلينت_هيلث` | `semanticapi_cli.api.APIClient.health` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_برينت_خطأ` | `semanticapi_cli.output.print_error` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_برينت_نتيجة` | `semanticapi_cli.output.print_result` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_بولد` | `semanticapi_cli.output.bold` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_خطأ` | `semanticapi_cli.output.error` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_ديم` | `semanticapi_cli.output.dim` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_سوكسيس` | `semanticapi_cli.output.success` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_فورمات_اجينتيك_نتيجة` | `semanticapi_cli.output.format_agentic_result` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_فورمات_بريفليغت_نتيجة` | `semanticapi_cli.output.format_preflight_result` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_فورمات_جسون` | `semanticapi_cli.output.format_json` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_فورمات_ديسكوفير_نتيجة` | `semanticapi_cli.output.format_discover_result` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_فورمات_ستاتوس_نتيجة` | `semanticapi_cli.output.format_status_result` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_فورمات_كويري_نتيجة` | `semanticapi_cli.output.format_query_result` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_كولورس` | `semanticapi_cli.output.Colors` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_كولوريز` | `semanticapi_cli.output.colorize` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_معلومات` | `semanticapi_cli.output.info` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_هل_تي` | `semanticapi_cli.output.is_tty` | دالة |
| `سيمانتيكابي_كلي_اوتبوت_وارنينج` | `semanticapi_cli.output.warning` | دالة |
| `سيمانتيكابي_كلي_كلي_إنشاء_بارسير` | `semanticapi_cli.cli.create_parser` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_إعداد` | `semanticapi_cli.cli.cmd_config` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_إعداد_شو` | `semanticapi_cli.cli.cmd_config_show` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_باتش` | `semanticapi_cli.cli.cmd_batch` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_بريفليغت` | `semanticapi_cli.cli.cmd_preflight` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_ديسكوفير` | `semanticapi_cli.cli.cmd_discover` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_ديسكوفير_ورل` | `semanticapi_cli.cli.cmd_discover_url` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_ستاتوس` | `semanticapi_cli.cli.cmd_status` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_سيرتش` | `semanticapi_cli.cli.cmd_search` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_كاتالوج` | `semanticapi_cli.cli.cmd_catalog` | دالة |
| `سيمانتيكابي_كلي_كلي_كمد_كويري` | `semanticapi_cli.cli.cmd_query` | دالة |
| `سيمانتيكابي_كلي_كلي_مين` | `semanticapi_cli.cli.main` | دالة |
| `سيمانتيكابي_كلي_إعداد_افتراضي_BASE_URL` | `semanticapi_cli.config.DEFAULT_BASE_URL` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_BLUE` | `semanticapi_cli.output.Colors.BLUE` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_BOLD` | `semanticapi_cli.output.Colors.BOLD` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_CYAN` | `semanticapi_cli.output.Colors.CYAN` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_DIM` | `semanticapi_cli.output.Colors.DIM` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_GREEN` | `semanticapi_cli.output.Colors.GREEN` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_RED` | `semanticapi_cli.output.Colors.RED` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_RESET` | `semanticapi_cli.output.Colors.RESET` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_WHITE` | `semanticapi_cli.output.Colors.WHITE` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_BLUE` | `semanticapi_cli.output.Colors.BRIGHT_BLUE` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_CYAN` | `semanticapi_cli.output.Colors.BRIGHT_CYAN` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_GREEN` | `semanticapi_cli.output.Colors.BRIGHT_GREEN` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_يلو` | `semanticapi_cli.output.Colors.BRIGHT_YELLOW` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_ماجينتا` | `semanticapi_cli.output.Colors.MAGENTA` | ثابت |
| `سيمانتيكابي_كلي_اوتبوت_كولورس_يلو` | `semanticapi_cli.output.Colors.YELLOW` | ثابت |
| `سيمانتيكابي_كلي_كلي_EXIT_AUTH_ريكويريد` | `semanticapi_cli.cli.EXIT_AUTH_REQUIRED` | ثابت |
| `سيمانتيكابي_كلي_كلي_EXIT_ERROR` | `semanticapi_cli.cli.EXIT_ERROR` | ثابت |
| `سيمانتيكابي_كلي_كلي_EXIT_سوكسيس` | `semanticapi_cli.cli.EXIT_SUCCESS` | ثابت |

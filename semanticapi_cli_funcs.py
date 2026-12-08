"""مولّد تلقائياً — مكتبة semanticapi_cli لـ APL.

مكتبة semanticapi_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semanticapi_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMANTICAPI_CLI_FUNCS = {
    "سيمانتيكابي_كلي_إعداد_امسح_إعداد": "semanticapi_cli.config.clear_config",
    "سيمانتيكابي_كلي_إعداد_جلب_أساس_ورل": "semanticapi_cli.config.get_base_url",
    "سيمانتيكابي_كلي_إعداد_جلب_ابي_مفتاح": "semanticapi_cli.config.get_api_key",
    "سيمانتيكابي_كلي_إعداد_حمّل_إعداد": "semanticapi_cli.config.load_config",
    "سيمانتيكابي_كلي_إعداد_ساف_إعداد": "semanticapi_cli.config.save_config",
    "سيمانتيكابي_كلي_إعداد_ضبط_أساس_ورل": "semanticapi_cli.config.set_base_url",
    "سيمانتيكابي_كلي_إعداد_ضبط_ابي_مفتاح": "semanticapi_cli.config.set_api_key",
    "سيمانتيكابي_كلي_إعداد_ينسور_إعداد_دير": "semanticapi_cli.config.ensure_config_dir",
    "سيمانتيكابي_كلي_ابي_API_خطأ": "semanticapi_cli.api.APIError",
    "سيمانتيكابي_كلي_ابي_API_كلينت": "semanticapi_cli.api.APIClient",
    "سيمانتيكابي_كلي_ابي_API_كلينت_اجينتيك": "semanticapi_cli.api.APIClient.agentic",
    "سيمانتيكابي_كلي_ابي_API_كلينت_بريفليغت": "semanticapi_cli.api.APIClient.preflight",
    "سيمانتيكابي_كلي_ابي_API_كلينت_ديسكوفير": "semanticapi_cli.api.APIClient.discover",
    "سيمانتيكابي_كلي_ابي_API_كلينت_ديسكوفير_ورل": "semanticapi_cli.api.APIClient.discover_url",
    "سيمانتيكابي_كلي_ابي_API_كلينت_سيرتش": "semanticapi_cli.api.APIClient.search",
    "سيمانتيكابي_كلي_ابي_API_كلينت_كاتالوج": "semanticapi_cli.api.APIClient.catalog",
    "سيمانتيكابي_كلي_ابي_API_كلينت_كاتالوج_إحصاءات": "semanticapi_cli.api.APIClient.catalog_stats",
    "سيمانتيكابي_كلي_ابي_API_كلينت_كويري": "semanticapi_cli.api.APIClient.query",
    "سيمانتيكابي_كلي_ابي_API_كلينت_كويري_باتش": "semanticapi_cli.api.APIClient.query_batch",
    "سيمانتيكابي_كلي_ابي_API_كلينت_هيلث": "semanticapi_cli.api.APIClient.health",
    "سيمانتيكابي_كلي_اوتبوت_برينت_خطأ": "semanticapi_cli.output.print_error",
    "سيمانتيكابي_كلي_اوتبوت_برينت_نتيجة": "semanticapi_cli.output.print_result",
    "سيمانتيكابي_كلي_اوتبوت_بولد": "semanticapi_cli.output.bold",
    "سيمانتيكابي_كلي_اوتبوت_خطأ": "semanticapi_cli.output.error",
    "سيمانتيكابي_كلي_اوتبوت_ديم": "semanticapi_cli.output.dim",
    "سيمانتيكابي_كلي_اوتبوت_سوكسيس": "semanticapi_cli.output.success",
    "سيمانتيكابي_كلي_اوتبوت_فورمات_اجينتيك_نتيجة": "semanticapi_cli.output.format_agentic_result",
    "سيمانتيكابي_كلي_اوتبوت_فورمات_بريفليغت_نتيجة": "semanticapi_cli.output.format_preflight_result",
    "سيمانتيكابي_كلي_اوتبوت_فورمات_جسون": "semanticapi_cli.output.format_json",
    "سيمانتيكابي_كلي_اوتبوت_فورمات_ديسكوفير_نتيجة": "semanticapi_cli.output.format_discover_result",
    "سيمانتيكابي_كلي_اوتبوت_فورمات_ستاتوس_نتيجة": "semanticapi_cli.output.format_status_result",
    "سيمانتيكابي_كلي_اوتبوت_فورمات_كويري_نتيجة": "semanticapi_cli.output.format_query_result",
    "سيمانتيكابي_كلي_اوتبوت_كولورس": "semanticapi_cli.output.Colors",
    "سيمانتيكابي_كلي_اوتبوت_كولوريز": "semanticapi_cli.output.colorize",
    "سيمانتيكابي_كلي_اوتبوت_معلومات": "semanticapi_cli.output.info",
    "سيمانتيكابي_كلي_اوتبوت_هل_تي": "semanticapi_cli.output.is_tty",
    "سيمانتيكابي_كلي_اوتبوت_وارنينج": "semanticapi_cli.output.warning",
    "سيمانتيكابي_كلي_كلي_إنشاء_بارسير": "semanticapi_cli.cli.create_parser",
    "سيمانتيكابي_كلي_كلي_كمد_إعداد": "semanticapi_cli.cli.cmd_config",
    "سيمانتيكابي_كلي_كلي_كمد_إعداد_شو": "semanticapi_cli.cli.cmd_config_show",
    "سيمانتيكابي_كلي_كلي_كمد_باتش": "semanticapi_cli.cli.cmd_batch",
    "سيمانتيكابي_كلي_كلي_كمد_بريفليغت": "semanticapi_cli.cli.cmd_preflight",
    "سيمانتيكابي_كلي_كلي_كمد_ديسكوفير": "semanticapi_cli.cli.cmd_discover",
    "سيمانتيكابي_كلي_كلي_كمد_ديسكوفير_ورل": "semanticapi_cli.cli.cmd_discover_url",
    "سيمانتيكابي_كلي_كلي_كمد_ستاتوس": "semanticapi_cli.cli.cmd_status",
    "سيمانتيكابي_كلي_كلي_كمد_سيرتش": "semanticapi_cli.cli.cmd_search",
    "سيمانتيكابي_كلي_كلي_كمد_كاتالوج": "semanticapi_cli.cli.cmd_catalog",
    "سيمانتيكابي_كلي_كلي_كمد_كويري": "semanticapi_cli.cli.cmd_query",
    "سيمانتيكابي_كلي_كلي_مين": "semanticapi_cli.cli.main",
}

SEMANTICAPI_CLI_CONSTS = {
    "سيمانتيكابي_كلي_إعداد_افتراضي_BASE_URL": "semanticapi_cli.config.DEFAULT_BASE_URL",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_BLUE": "semanticapi_cli.output.Colors.BLUE",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_BOLD": "semanticapi_cli.output.Colors.BOLD",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_CYAN": "semanticapi_cli.output.Colors.CYAN",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_DIM": "semanticapi_cli.output.Colors.DIM",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_GREEN": "semanticapi_cli.output.Colors.GREEN",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_RED": "semanticapi_cli.output.Colors.RED",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_RESET": "semanticapi_cli.output.Colors.RESET",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_WHITE": "semanticapi_cli.output.Colors.WHITE",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_BLUE": "semanticapi_cli.output.Colors.BRIGHT_BLUE",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_CYAN": "semanticapi_cli.output.Colors.BRIGHT_CYAN",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_GREEN": "semanticapi_cli.output.Colors.BRIGHT_GREEN",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_بريغت_يلو": "semanticapi_cli.output.Colors.BRIGHT_YELLOW",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_ماجينتا": "semanticapi_cli.output.Colors.MAGENTA",
    "سيمانتيكابي_كلي_اوتبوت_كولورس_يلو": "semanticapi_cli.output.Colors.YELLOW",
    "سيمانتيكابي_كلي_كلي_EXIT_AUTH_ريكويريد": "semanticapi_cli.cli.EXIT_AUTH_REQUIRED",
    "سيمانتيكابي_كلي_كلي_EXIT_ERROR": "semanticapi_cli.cli.EXIT_ERROR",
    "سيمانتيكابي_كلي_كلي_EXIT_سوكسيس": "semanticapi_cli.cli.EXIT_SUCCESS",
}

IMPORT_MODULES = ['semanticapi_cli', 'semanticapi_cli.api', 'semanticapi_cli.cli', 'semanticapi_cli.config', 'semanticapi_cli.output']
IMPORT_CHECK = r"(?<![\w.])(?:semanticapi_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMANTICAPI_CLI_HELP = [
    "# semanticapi_cli - مكتبة semanticapi_cli للغة APL",
]

_SEMANTICAPI_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semanticapi_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMANTICAPI_CLI_CONSTS:
        return SEMANTICAPI_CLI_CONSTS[word]
    if word in SEMANTICAPI_CLI_FUNCS:
        return SEMANTICAPI_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMANTICAPI_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMANTICAPI_CLI_TOKEN.sub(_semanticapi_cli_replace, text)

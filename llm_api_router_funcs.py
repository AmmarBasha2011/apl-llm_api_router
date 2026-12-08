"""مولّد تلقائياً — مكتبة llm_api_router لـ APL.

مكتبة llm_api_router للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_api_router، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_API_ROUTER_FUNCS = {
    "لم_ابي_راوتير_أنواع_بروفيدير_إعداد": "llm_api_router.types.ProviderConfig",
    "لم_ابي_راوتير_أنواع_تشويك": "llm_api_router.types.Choice",
    "لم_ابي_راوتير_أنواع_مقطع_تشويك": "llm_api_router.types.ChunkChoice",
    "لم_ابي_راوتير_أنواع_ميساج": "llm_api_router.types.Message",
    "لم_ابي_راوتير_أنواع_وساج": "llm_api_router.types.Usage",
    "لم_ابي_راوتير_أنواع_ونيفيد_ريسبونس": "llm_api_router.types.UnifiedResponse",
    "لم_ابي_راوتير_أنواع_ونيفيد_ريكويست": "llm_api_router.types.UnifiedRequest",
    "لم_ابي_راوتير_أنواع_ونيفيد_مقطع": "llm_api_router.types.UnifiedChunk",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير": "llm_api_router.providers.base.BaseProvider",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.base.BaseProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.base.BaseProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_سيند_ريكويست": "llm_api_router.providers.base.BaseProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.base.BaseProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.base.BaseProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.base.BaseProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير": "llm_api_router.providers.aliyun.AliyunProvider",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.aliyun.AliyunProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.aliyun.AliyunProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_سيند_ريكويست": "llm_api_router.providers.aliyun.AliyunProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.aliyun.AliyunProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.aliyun.AliyunProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.aliyun.AliyunProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير": "llm_api_router.providers.anthropic.AnthropicProvider",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.anthropic.AnthropicProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.anthropic.AnthropicProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_سيند_ريكويست": "llm_api_router.providers.anthropic.AnthropicProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.anthropic.AnthropicProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.anthropic.AnthropicProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.anthropic.AnthropicProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير": "llm_api_router.providers.gemini.GeminiProvider",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.gemini.GeminiProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.gemini.GeminiProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_سيند_ريكويست": "llm_api_router.providers.gemini.GeminiProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.gemini.GeminiProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.gemini.GeminiProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.gemini.GeminiProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير": "llm_api_router.providers.deepseek.DeepSeekProvider",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.deepseek.DeepSeekProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.deepseek.DeepSeekProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_سيند_ريكويست": "llm_api_router.providers.deepseek.DeepSeekProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.deepseek.DeepSeekProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.deepseek.DeepSeekProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.deepseek.DeepSeekProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير": "llm_api_router.providers.zhipu.ZhipuProvider",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.zhipu.ZhipuProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.zhipu.ZhipuProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_سيند_ريكويست": "llm_api_router.providers.zhipu.ZhipuProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.zhipu.ZhipuProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.zhipu.ZhipuProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.zhipu.ZhipuProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير": "llm_api_router.providers.xai.XAIProvider",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.xai.XAIProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.xai.XAIProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_سيند_ريكويست": "llm_api_router.providers.xai.XAIProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.xai.XAIProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.xai.XAIProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.xai.XAIProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير": "llm_api_router.providers.openrouter.OpenRouterProvider",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.openrouter.OpenRouterProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.openrouter.OpenRouterProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_سيند_ريكويست": "llm_api_router.providers.openrouter.OpenRouterProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.openrouter.OpenRouterProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.openrouter.OpenRouterProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.openrouter.OpenRouterProvider.convert_request",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير": "llm_api_router.providers.openai.OpenAIProvider",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_تدفق_ريكويست": "llm_api_router.providers.openai.OpenAIProvider.stream_request",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_تدفق_ريكويست_اسينك": "llm_api_router.providers.openai.OpenAIProvider.stream_request_async",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_سيند_ريكويست": "llm_api_router.providers.openai.OpenAIProvider.send_request",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_سيند_ريكويست_اسينك": "llm_api_router.providers.openai.OpenAIProvider.send_request_async",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_كونفيرت_ريسبونس": "llm_api_router.providers.openai.OpenAIProvider.convert_response",
    "لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_كونفيرت_ريكويست": "llm_api_router.providers.openai.OpenAIProvider.convert_request",
    "لم_ابي_راوتير_فاكتوري_بروفيدير_فاكتوري": "llm_api_router.factory.ProviderFactory",
    "لم_ابي_راوتير_فاكتوري_بروفيدير_فاكتوري_جلب_بروفيدير": "llm_api_router.factory.ProviderFactory.get_provider",
    "لم_ابي_راوتير_فاكتوري_بروفيدير_فاكتوري_ريجيستير": "llm_api_router.factory.ProviderFactory.register",
    "لم_ابي_راوتير_كلينت_اسينك_تشات": "llm_api_router.client.AsyncChat",
    "لم_ابي_راوتير_كلينت_اسينك_كلينت": "llm_api_router.client.AsyncClient",
    "لم_ابي_راوتير_كلينت_اسينك_كلينت_أغلق": "llm_api_router.client.AsyncClient.close",
    "لم_ابي_راوتير_كلينت_اسينك_كومبليتيونس": "llm_api_router.client.AsyncCompletions",
    "لم_ابي_راوتير_كلينت_اسينك_كومبليتيونس_إنشاء": "llm_api_router.client.AsyncCompletions.create",
    "لم_ابي_راوتير_كلينت_تشات": "llm_api_router.client.Chat",
    "لم_ابي_راوتير_كلينت_كلينت": "llm_api_router.client.Client",
    "لم_ابي_راوتير_كلينت_كلينت_أغلق": "llm_api_router.client.Client.close",
    "لم_ابي_راوتير_كلينت_كومبليتيونس": "llm_api_router.client.Completions",
    "لم_ابي_راوتير_كلينت_كومبليتيونس_إنشاء": "llm_api_router.client.Completions.create",
    "لم_ابي_راوتير_يكسيبتيونس_LLM_راوتير_خطأ": "llm_api_router.exceptions.LLMRouterError",
    "لم_ابي_راوتير_يكسيبتيونس_اوثينتيكاتيون_خطأ": "llm_api_router.exceptions.AuthenticationError",
    "لم_ابي_راوتير_يكسيبتيونس_بروفيدير_خطأ": "llm_api_router.exceptions.ProviderError",
    "لم_ابي_راوتير_يكسيبتيونس_تدفق_خطأ": "llm_api_router.exceptions.StreamError",
    "لم_ابي_راوتير_يكسيبتيونس_معدل_حد_خطأ": "llm_api_router.exceptions.RateLimitError",
}

LLM_API_ROUTER_CONSTS = {
}

IMPORT_MODULES = ['llm_api_router', 'llm_api_router.client', 'llm_api_router.exceptions', 'llm_api_router.factory', 'llm_api_router.providers.aliyun', 'llm_api_router.providers.anthropic', 'llm_api_router.providers.base', 'llm_api_router.providers.deepseek', 'llm_api_router.providers.gemini', 'llm_api_router.providers.openai', 'llm_api_router.providers.openrouter', 'llm_api_router.providers.xai', 'llm_api_router.providers.zhipu', 'llm_api_router.types']
IMPORT_CHECK = r"(?<![\w.])(?:llm_api_router)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_API_ROUTER_HELP = [
    "# llm_api_router - مكتبة llm_api_router للغة APL",
]

_LLM_API_ROUTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_api_router_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_API_ROUTER_CONSTS:
        return LLM_API_ROUTER_CONSTS[word]
    if word in LLM_API_ROUTER_FUNCS:
        return LLM_API_ROUTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_API_ROUTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_API_ROUTER_TOKEN.sub(_llm_api_router_replace, text)

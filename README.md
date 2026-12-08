# مكتبة llm_api_router للغة APL

مكتبة llm_api_router للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llm_api_router`.

## التثبيت

```
عمار مكتبة تحميل llm_api_router
```

أو من داخل مشروعك:

```apl
استورد llm_api_router
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llm_api_router`، فلازم تكون متسطبة:

```
pip install llm-api-router
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لم_ابي_راوتير_أنواع_بروفيدير_إعداد` | `llm_api_router.types.ProviderConfig` | دالة |
| `لم_ابي_راوتير_أنواع_تشويك` | `llm_api_router.types.Choice` | دالة |
| `لم_ابي_راوتير_أنواع_مقطع_تشويك` | `llm_api_router.types.ChunkChoice` | دالة |
| `لم_ابي_راوتير_أنواع_ميساج` | `llm_api_router.types.Message` | دالة |
| `لم_ابي_راوتير_أنواع_وساج` | `llm_api_router.types.Usage` | دالة |
| `لم_ابي_راوتير_أنواع_ونيفيد_ريسبونس` | `llm_api_router.types.UnifiedResponse` | دالة |
| `لم_ابي_راوتير_أنواع_ونيفيد_ريكويست` | `llm_api_router.types.UnifiedRequest` | دالة |
| `لم_ابي_راوتير_أنواع_ونيفيد_مقطع` | `llm_api_router.types.UnifiedChunk` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير` | `llm_api_router.providers.base.BaseProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.base.BaseProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.base.BaseProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.base.BaseProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.base.BaseProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.base.BaseProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_أساس_أساس_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.base.BaseProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير` | `llm_api_router.providers.aliyun.AliyunProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.aliyun.AliyunProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.aliyun.AliyunProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.aliyun.AliyunProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.aliyun.AliyunProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.aliyun.AliyunProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_اليون_اليون_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.aliyun.AliyunProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير` | `llm_api_router.providers.anthropic.AnthropicProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.anthropic.AnthropicProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.anthropic.AnthropicProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.anthropic.AnthropicProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.anthropic.AnthropicProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.anthropic.AnthropicProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.anthropic.AnthropicProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير` | `llm_api_router.providers.gemini.GeminiProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.gemini.GeminiProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.gemini.GeminiProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.gemini.GeminiProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.gemini.GeminiProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.gemini.GeminiProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_جيميني_جيميني_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.gemini.GeminiProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير` | `llm_api_router.providers.deepseek.DeepSeekProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.deepseek.DeepSeekProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.deepseek.DeepSeekProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.deepseek.DeepSeekProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.deepseek.DeepSeekProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.deepseek.DeepSeekProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_ديبسيك_ديب_ابحث_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.deepseek.DeepSeekProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير` | `llm_api_router.providers.zhipu.ZhipuProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.zhipu.ZhipuProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.zhipu.ZhipuProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.zhipu.ZhipuProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.zhipu.ZhipuProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.zhipu.ZhipuProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_زهيبو_زهيبو_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.zhipu.ZhipuProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير` | `llm_api_router.providers.xai.XAIProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.xai.XAIProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.xai.XAIProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.xai.XAIProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.xai.XAIProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.xai.XAIProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_كسي_XAI_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.xai.XAIProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير` | `llm_api_router.providers.openrouter.OpenRouterProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.openrouter.OpenRouterProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.openrouter.OpenRouterProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.openrouter.OpenRouterProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.openrouter.OpenRouterProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.openrouter.OpenRouterProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبينراوتير_افتح_راوتير_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.openrouter.OpenRouterProvider.convert_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير` | `llm_api_router.providers.openai.OpenAIProvider` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_تدفق_ريكويست` | `llm_api_router.providers.openai.OpenAIProvider.stream_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_تدفق_ريكويست_اسينك` | `llm_api_router.providers.openai.OpenAIProvider.stream_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_سيند_ريكويست` | `llm_api_router.providers.openai.OpenAIProvider.send_request` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_سيند_ريكويست_اسينك` | `llm_api_router.providers.openai.OpenAIProvider.send_request_async` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_كونفيرت_ريسبونس` | `llm_api_router.providers.openai.OpenAIProvider.convert_response` | دالة |
| `لم_ابي_راوتير_بروفيديرس_وبيني_افتح_AI_بروفيدير_كونفيرت_ريكويست` | `llm_api_router.providers.openai.OpenAIProvider.convert_request` | دالة |
| `لم_ابي_راوتير_فاكتوري_بروفيدير_فاكتوري` | `llm_api_router.factory.ProviderFactory` | دالة |
| `لم_ابي_راوتير_فاكتوري_بروفيدير_فاكتوري_جلب_بروفيدير` | `llm_api_router.factory.ProviderFactory.get_provider` | دالة |
| `لم_ابي_راوتير_فاكتوري_بروفيدير_فاكتوري_ريجيستير` | `llm_api_router.factory.ProviderFactory.register` | دالة |
| `لم_ابي_راوتير_كلينت_اسينك_تشات` | `llm_api_router.client.AsyncChat` | دالة |
| `لم_ابي_راوتير_كلينت_اسينك_كلينت` | `llm_api_router.client.AsyncClient` | دالة |
| `لم_ابي_راوتير_كلينت_اسينك_كلينت_أغلق` | `llm_api_router.client.AsyncClient.close` | دالة |
| `لم_ابي_راوتير_كلينت_اسينك_كومبليتيونس` | `llm_api_router.client.AsyncCompletions` | دالة |
| `لم_ابي_راوتير_كلينت_اسينك_كومبليتيونس_إنشاء` | `llm_api_router.client.AsyncCompletions.create` | دالة |
| `لم_ابي_راوتير_كلينت_تشات` | `llm_api_router.client.Chat` | دالة |
| `لم_ابي_راوتير_كلينت_كلينت` | `llm_api_router.client.Client` | دالة |
| `لم_ابي_راوتير_كلينت_كلينت_أغلق` | `llm_api_router.client.Client.close` | دالة |
| `لم_ابي_راوتير_كلينت_كومبليتيونس` | `llm_api_router.client.Completions` | دالة |
| `لم_ابي_راوتير_كلينت_كومبليتيونس_إنشاء` | `llm_api_router.client.Completions.create` | دالة |
| `لم_ابي_راوتير_يكسيبتيونس_LLM_راوتير_خطأ` | `llm_api_router.exceptions.LLMRouterError` | دالة |
| `لم_ابي_راوتير_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `llm_api_router.exceptions.AuthenticationError` | دالة |
| `لم_ابي_راوتير_يكسيبتيونس_بروفيدير_خطأ` | `llm_api_router.exceptions.ProviderError` | دالة |
| `لم_ابي_راوتير_يكسيبتيونس_تدفق_خطأ` | `llm_api_router.exceptions.StreamError` | دالة |
| `لم_ابي_راوتير_يكسيبتيونس_معدل_حد_خطأ` | `llm_api_router.exceptions.RateLimitError` | دالة |

Last updated: 2026-12-24

# مكتبة address للغة APL

مكتبة address للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `address`.

## التثبيت

```
عمار مكتبة تحميل address
```

أو من داخل مشروعك:

```apl
استورد address
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `address`، فلازم تكون متسطبة:

```
pip install address-sdk
```

## الكلمات اللي بتضيفها

**155 عنصراً عربياً** (الدوال: 154، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادريس_API_خطأ` | `address.APIError` | دالة |
| `ادريس_API_ريسبونس_فاليداتيون_خطأ` | `address.APIResponseValidationError` | دالة |
| `ادريس_API_ستاتوس_خطأ` | `address.APIStatusError` | دالة |
| `ادريس_API_كونيكتيون_خطأ` | `address.APIConnectionError` | دالة |
| `ادريس_API_مهلة_خطأ` | `address.APITimeoutError` | دالة |
| `ادريس_أساس_موديل` | `address.BaseModel` | دالة |
| `ادريس_أساس_موديل_إلى_جسون` | `address.BaseModel.to_json` | دالة |
| `ادريس_أساس_موديل_إلى_قاموس` | `address.BaseModel.to_dict` | دالة |
| `ادريس_أساس_موديل_كونستروكت` | `address.BaseModel.construct` | دالة |
| `ادريس_أساس_موديل_موديل_كونستروكت` | `address.BaseModel.model_construct` | دالة |
| `ادريس_أنواع_ادريس_ريتريف_ريسبونس_ادريس_ريتريف_ريسبونس` | `address.types.address_retrieve_response.AddressRetrieveResponse` | دالة |
| `ادريس_أنواع_ادريس_قائمة_بارامس_ادريس_قائمة_بارامس` | `address.types.address_list_params.AddressListParams` | دالة |
| `ادريس_أنواع_ادريس_قائمة_ريسبونس_ادريس_قائمة_ريسبونس_عنصر` | `address.types.address_list_response.AddressListResponseItem` | دالة |
| `ادريس_أنواع_اعكس_جيوكود_بارامس_اعكس_جيوكود_بارامس` | `address.types.reverse_geocode_params.ReverseGeocodeParams` | دالة |
| `ادريس_أنواع_اعكس_جيوكود_ريسبونس_اعكس_جيوكود_ريسبونس_عنصر` | `address.types.reverse_geocode_response.ReverseGeocodeResponseItem` | دالة |
| `ادريس_أنواع_تشالينج_ريتريف_ريسبونس_تشالينج_ريتريف_ريسبونس` | `address.types.challenge_retrieve_response.ChallengeRetrieveResponse` | دالة |
| `ادريس_أنواع_جلب_ابي_معلومات_ريسبونس_جلب_API_معلومات_ريسبونس` | `address.types.get_api_info_response.GetAPIInfoResponse` | دالة |
| `ادريس_أنواع_ريكويست_مفتاح_إنشاء_بارامس_ريكويست_مفتاح_إنشاء_بارامس` | `address.types.request_key_create_params.RequestKeyCreateParams` | دالة |
| `ادريس_أنواع_ريكويست_مفتاح_إنشاء_ريسبونس_ريكويست_مفتاح_إنشاء_ريسبونس` | `address.types.request_key_create_response.RequestKeyCreateResponse` | دالة |
| `ادريس_أنواع_سيرتش_كويري_بارامس_سيرتش_كويري_بارامس` | `address.types.search_query_params.SearchQueryParams` | دالة |
| `ادريس_أنواع_سيرتش_كويري_ريسبونس_سيرتش_كويري_ريسبونس_عنصر` | `address.types.search_query_response.SearchQueryResponseItem` | دالة |
| `ادريس_أنواع_ميتا_ريتريف_ريسبونس_ميتا_ريتريف_ريسبونس` | `address.types.meta_retrieve_response.MetaRetrieveResponse` | دالة |
| `ادريس_أنواع_هيلث_تشيك_ريسبونس_هيلث_تشيك_ريسبونس` | `address.types.health_check_response.HealthCheckResponse` | دالة |
| `ادريس_ادريس` | `address.Address` | دالة |
| `ادريس_ادريس_ادريسيس` | `address.Address.addresses` | دالة |
| `ادريس_ادريس_اعكس` | `address.Address.reverse` | دالة |
| `ادريس_ادريس_انسخ` | `address.Address.copy` | دالة |
| `ادريس_ادريس_تشالينج` | `address.Address.challenge` | دالة |
| `ادريس_ادريس_جلب_ابي_معلومات` | `address.Address.get_api_info` | دالة |
| `ادريس_ادريس_خطأ` | `address.AddressError` | دالة |
| `ادريس_ادريس_ريكويست_مفتاح` | `address.Address.request_key` | دالة |
| `ادريس_ادريس_سيرتش` | `address.Address.search` | دالة |
| `ادريس_ادريس_ميتا` | `address.Address.meta` | دالة |
| `ادريس_ادريس_هيلث` | `address.Address.health` | دالة |
| `ادريس_ادريس_ويث_خيارات` | `address.Address.with_options` | دالة |
| `ادريس_ادريس_ويث_راو_ريسبونس` | `address.Address.with_raw_response` | دالة |
| `ادريس_ادريس_ويث_ستريمينج_ريسبونس` | `address.Address.with_streaming_response` | دالة |
| `ادريس_اسينك_ادريس` | `address.AsyncAddress` | دالة |
| `ادريس_اسينك_ادريس_ادريسيس` | `address.AsyncAddress.addresses` | دالة |
| `ادريس_اسينك_ادريس_اعكس` | `address.AsyncAddress.reverse` | دالة |
| `ادريس_اسينك_ادريس_انسخ` | `address.AsyncAddress.copy` | دالة |
| `ادريس_اسينك_ادريس_تشالينج` | `address.AsyncAddress.challenge` | دالة |
| `ادريس_اسينك_ادريس_جلب_ابي_معلومات` | `address.AsyncAddress.get_api_info` | دالة |
| `ادريس_اسينك_ادريس_ريكويست_مفتاح` | `address.AsyncAddress.request_key` | دالة |
| `ادريس_اسينك_ادريس_سيرتش` | `address.AsyncAddress.search` | دالة |
| `ادريس_اسينك_ادريس_ميتا` | `address.AsyncAddress.meta` | دالة |
| `ادريس_اسينك_ادريس_هيلث` | `address.AsyncAddress.health` | دالة |
| `ادريس_اسينك_ادريس_ويث_خيارات` | `address.AsyncAddress.with_options` | دالة |
| `ادريس_اسينك_ادريس_ويث_راو_ريسبونس` | `address.AsyncAddress.with_raw_response` | دالة |
| `ادريس_اسينك_ادريس_ويث_ستريمينج_ريسبونس` | `address.AsyncAddress.with_streaming_response` | دالة |
| `ادريس_اسينك_تدفق` | `address.AsyncStream` | دالة |
| `ادريس_اسينك_تدفق_أغلق` | `address.AsyncStream.close` | دالة |
| `ادريس_اوثينتيكاتيون_خطأ` | `address.AuthenticationError` | دالة |
| `ادريس_باد_ريكويست_خطأ` | `address.BadRequestError` | دالة |
| `ادريس_بيرميسيون_دينيد_خطأ` | `address.PermissionDeniedError` | دالة |
| `ادريس_تدفق` | `address.Stream` | دالة |
| `ادريس_تدفق_أغلق` | `address.Stream.close` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك` | `address.resources.addresses.AddressesResource` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ريتريف` | `address.resources.addresses.AddressesResource.retrieve` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_قائمة` | `address.resources.addresses.AddressesResource.list` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_راو_ريسبونس` | `address.resources.addresses.AddressesResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.addresses.AddressesResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.addresses.AddressesResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.addresses.AddressesResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك` | `address.resources.addresses.AsyncAddressesResource` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ريتريف` | `address.resources.addresses.AsyncAddressesResource.retrieve` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_قائمة` | `address.resources.addresses.AsyncAddressesResource.list` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_راو_ريسبونس` | `address.resources.addresses.AsyncAddressesResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.addresses.AsyncAddressesResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.addresses.AsyncAddressesResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.addresses.AsyncAddressesResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك` | `address.resources.reverse.AsyncReverseResource` | دالة |
| `ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_جيوكود` | `address.resources.reverse.AsyncReverseResource.geocode` | دالة |
| `ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_راو_ريسبونس` | `address.resources.reverse.AsyncReverseResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.reverse.AsyncReverseResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.reverse.AsyncReverseResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.reverse.AsyncReverseResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_اعكس_اعكس_ريساورك` | `address.resources.reverse.ReverseResource` | دالة |
| `ادريس_ريساورسيس_اعكس_اعكس_ريساورك_جيوكود` | `address.resources.reverse.ReverseResource.geocode` | دالة |
| `ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_راو_ريسبونس` | `address.resources.reverse.ReverseResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.reverse.ReverseResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.reverse.ReverseResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.reverse.ReverseResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك` | `address.resources.challenge.AsyncChallengeResource` | دالة |
| `ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ريتريف` | `address.resources.challenge.AsyncChallengeResource.retrieve` | دالة |
| `ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_راو_ريسبونس` | `address.resources.challenge.AsyncChallengeResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.challenge.AsyncChallengeResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.challenge.AsyncChallengeResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.challenge.AsyncChallengeResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك` | `address.resources.challenge.ChallengeResource` | دالة |
| `ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ريتريف` | `address.resources.challenge.ChallengeResource.retrieve` | دالة |
| `ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_راو_ريسبونس` | `address.resources.challenge.ChallengeResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.challenge.ChallengeResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.challenge.ChallengeResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.challenge.ChallengeResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك` | `address.resources.request_key.AsyncRequestKeyResource` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_إنشاء` | `address.resources.request_key.AsyncRequestKeyResource.create` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس` | `address.resources.request_key.AsyncRequestKeyResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.request_key.AsyncRequestKeyResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.request_key.AsyncRequestKeyResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.request_key.AsyncRequestKeyResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك` | `address.resources.request_key.RequestKeyResource` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_إنشاء` | `address.resources.request_key.RequestKeyResource.create` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس` | `address.resources.request_key.RequestKeyResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.request_key.RequestKeyResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.request_key.RequestKeyResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.request_key.RequestKeyResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك` | `address.resources.search.AsyncSearchResource` | دالة |
| `ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_كويري` | `address.resources.search.AsyncSearchResource.query` | دالة |
| `ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_راو_ريسبونس` | `address.resources.search.AsyncSearchResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.search.AsyncSearchResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.search.AsyncSearchResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.search.AsyncSearchResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك` | `address.resources.search.SearchResource` | دالة |
| `ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_كويري` | `address.resources.search.SearchResource.query` | دالة |
| `ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_راو_ريسبونس` | `address.resources.search.SearchResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.search.SearchResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.search.SearchResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.search.SearchResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك` | `address.resources.meta.AsyncMetaResource` | دالة |
| `ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ريتريف` | `address.resources.meta.AsyncMetaResource.retrieve` | دالة |
| `ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_راو_ريسبونس` | `address.resources.meta.AsyncMetaResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.meta.AsyncMetaResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.meta.AsyncMetaResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.meta.AsyncMetaResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_ميتا_ميتا_ريساورك` | `address.resources.meta.MetaResource` | دالة |
| `ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ريتريف` | `address.resources.meta.MetaResource.retrieve` | دالة |
| `ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_راو_ريسبونس` | `address.resources.meta.MetaResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.meta.MetaResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.meta.MetaResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.meta.MetaResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك` | `address.resources.health.AsyncHealthResource` | دالة |
| `ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_تشيك` | `address.resources.health.AsyncHealthResource.check` | دالة |
| `ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_راو_ريسبونس` | `address.resources.health.AsyncHealthResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.health.AsyncHealthResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.health.AsyncHealthResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.health.AsyncHealthResourceWithStreamingResponse` | دالة |
| `ادريس_ريساورسيس_هيلث_هيلث_ريساورك` | `address.resources.health.HealthResource` | دالة |
| `ادريس_ريساورسيس_هيلث_هيلث_ريساورك_تشيك` | `address.resources.health.HealthResource.check` | دالة |
| `ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_راو_ريسبونس` | `address.resources.health.HealthResource.with_raw_response` | دالة |
| `ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_راو_ريسبونس_2` | `address.resources.health.HealthResourceWithRawResponse` | دالة |
| `ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_ستريمينج_ريسبونس` | `address.resources.health.HealthResource.with_streaming_response` | دالة |
| `ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_ستريمينج_ريسبونس_2` | `address.resources.health.HealthResourceWithStreamingResponse` | دالة |
| `ادريس_ريكويست_خيارات` | `address.RequestOptions` | دالة |
| `ادريس_كونفليكت_خطأ` | `address.ConflictError` | دالة |
| `ادريس_معدل_حد_خطأ` | `address.RateLimitError` | دالة |
| `ادريس_ملف_فروم_مسار` | `address.file_from_path` | دالة |
| `ادريس_مهلة` | `address.Timeout` | دالة |
| `ادريس_مهلة_اس_قاموس` | `address.Timeout.as_dict` | دالة |
| `ادريس_نوت_جيفين` | `address.NotGiven` | دالة |
| `ادريس_نوت_فاوند_خطأ` | `address.NotFoundError` | دالة |
| `ادريس_وميت` | `address.Omit` | دالة |
| `ادريس_ونبروسيسابل_ينتيتي_خطأ` | `address.UnprocessableEntityError` | دالة |
| `ادريس_ينتيرنال_سيرفير_خطأ` | `address.InternalServerError` | دالة |
| `ادريس_افتراضي_MAX_ريتريس` | `address.DEFAULT_MAX_RETRIES` | ثابت |

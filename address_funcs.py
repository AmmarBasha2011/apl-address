"""مولّد تلقائياً — مكتبة address لـ APL.

مكتبة address للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية address، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADDRESS_FUNCS = {
    "ادريس_API_خطأ": "address.APIError",
    "ادريس_API_ريسبونس_فاليداتيون_خطأ": "address.APIResponseValidationError",
    "ادريس_API_ستاتوس_خطأ": "address.APIStatusError",
    "ادريس_API_كونيكتيون_خطأ": "address.APIConnectionError",
    "ادريس_API_مهلة_خطأ": "address.APITimeoutError",
    "ادريس_أساس_موديل": "address.BaseModel",
    "ادريس_أساس_موديل_إلى_جسون": "address.BaseModel.to_json",
    "ادريس_أساس_موديل_إلى_قاموس": "address.BaseModel.to_dict",
    "ادريس_أساس_موديل_كونستروكت": "address.BaseModel.construct",
    "ادريس_أساس_موديل_موديل_كونستروكت": "address.BaseModel.model_construct",
    "ادريس_أنواع_ادريس_ريتريف_ريسبونس_ادريس_ريتريف_ريسبونس": "address.types.address_retrieve_response.AddressRetrieveResponse",
    "ادريس_أنواع_ادريس_قائمة_بارامس_ادريس_قائمة_بارامس": "address.types.address_list_params.AddressListParams",
    "ادريس_أنواع_ادريس_قائمة_ريسبونس_ادريس_قائمة_ريسبونس_عنصر": "address.types.address_list_response.AddressListResponseItem",
    "ادريس_أنواع_اعكس_جيوكود_بارامس_اعكس_جيوكود_بارامس": "address.types.reverse_geocode_params.ReverseGeocodeParams",
    "ادريس_أنواع_اعكس_جيوكود_ريسبونس_اعكس_جيوكود_ريسبونس_عنصر": "address.types.reverse_geocode_response.ReverseGeocodeResponseItem",
    "ادريس_أنواع_تشالينج_ريتريف_ريسبونس_تشالينج_ريتريف_ريسبونس": "address.types.challenge_retrieve_response.ChallengeRetrieveResponse",
    "ادريس_أنواع_جلب_ابي_معلومات_ريسبونس_جلب_API_معلومات_ريسبونس": "address.types.get_api_info_response.GetAPIInfoResponse",
    "ادريس_أنواع_ريكويست_مفتاح_إنشاء_بارامس_ريكويست_مفتاح_إنشاء_بارامس": "address.types.request_key_create_params.RequestKeyCreateParams",
    "ادريس_أنواع_ريكويست_مفتاح_إنشاء_ريسبونس_ريكويست_مفتاح_إنشاء_ريسبونس": "address.types.request_key_create_response.RequestKeyCreateResponse",
    "ادريس_أنواع_سيرتش_كويري_بارامس_سيرتش_كويري_بارامس": "address.types.search_query_params.SearchQueryParams",
    "ادريس_أنواع_سيرتش_كويري_ريسبونس_سيرتش_كويري_ريسبونس_عنصر": "address.types.search_query_response.SearchQueryResponseItem",
    "ادريس_أنواع_ميتا_ريتريف_ريسبونس_ميتا_ريتريف_ريسبونس": "address.types.meta_retrieve_response.MetaRetrieveResponse",
    "ادريس_أنواع_هيلث_تشيك_ريسبونس_هيلث_تشيك_ريسبونس": "address.types.health_check_response.HealthCheckResponse",
    "ادريس_ادريس": "address.Address",
    "ادريس_ادريس_ادريسيس": "address.Address.addresses",
    "ادريس_ادريس_اعكس": "address.Address.reverse",
    "ادريس_ادريس_انسخ": "address.Address.copy",
    "ادريس_ادريس_تشالينج": "address.Address.challenge",
    "ادريس_ادريس_جلب_ابي_معلومات": "address.Address.get_api_info",
    "ادريس_ادريس_خطأ": "address.AddressError",
    "ادريس_ادريس_ريكويست_مفتاح": "address.Address.request_key",
    "ادريس_ادريس_سيرتش": "address.Address.search",
    "ادريس_ادريس_ميتا": "address.Address.meta",
    "ادريس_ادريس_هيلث": "address.Address.health",
    "ادريس_ادريس_ويث_خيارات": "address.Address.with_options",
    "ادريس_ادريس_ويث_راو_ريسبونس": "address.Address.with_raw_response",
    "ادريس_ادريس_ويث_ستريمينج_ريسبونس": "address.Address.with_streaming_response",
    "ادريس_اسينك_ادريس": "address.AsyncAddress",
    "ادريس_اسينك_ادريس_ادريسيس": "address.AsyncAddress.addresses",
    "ادريس_اسينك_ادريس_اعكس": "address.AsyncAddress.reverse",
    "ادريس_اسينك_ادريس_انسخ": "address.AsyncAddress.copy",
    "ادريس_اسينك_ادريس_تشالينج": "address.AsyncAddress.challenge",
    "ادريس_اسينك_ادريس_جلب_ابي_معلومات": "address.AsyncAddress.get_api_info",
    "ادريس_اسينك_ادريس_ريكويست_مفتاح": "address.AsyncAddress.request_key",
    "ادريس_اسينك_ادريس_سيرتش": "address.AsyncAddress.search",
    "ادريس_اسينك_ادريس_ميتا": "address.AsyncAddress.meta",
    "ادريس_اسينك_ادريس_هيلث": "address.AsyncAddress.health",
    "ادريس_اسينك_ادريس_ويث_خيارات": "address.AsyncAddress.with_options",
    "ادريس_اسينك_ادريس_ويث_راو_ريسبونس": "address.AsyncAddress.with_raw_response",
    "ادريس_اسينك_ادريس_ويث_ستريمينج_ريسبونس": "address.AsyncAddress.with_streaming_response",
    "ادريس_اسينك_تدفق": "address.AsyncStream",
    "ادريس_اسينك_تدفق_أغلق": "address.AsyncStream.close",
    "ادريس_اوثينتيكاتيون_خطأ": "address.AuthenticationError",
    "ادريس_باد_ريكويست_خطأ": "address.BadRequestError",
    "ادريس_بيرميسيون_دينيد_خطأ": "address.PermissionDeniedError",
    "ادريس_تدفق": "address.Stream",
    "ادريس_تدفق_أغلق": "address.Stream.close",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك": "address.resources.addresses.AddressesResource",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ريتريف": "address.resources.addresses.AddressesResource.retrieve",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_قائمة": "address.resources.addresses.AddressesResource.list",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_راو_ريسبونس": "address.resources.addresses.AddressesResource.with_raw_response",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_راو_ريسبونس_2": "address.resources.addresses.AddressesResourceWithRawResponse",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.addresses.AddressesResource.with_streaming_response",
    "ادريس_ريساورسيس_ادريسيس_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.addresses.AddressesResourceWithStreamingResponse",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك": "address.resources.addresses.AsyncAddressesResource",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ريتريف": "address.resources.addresses.AsyncAddressesResource.retrieve",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_قائمة": "address.resources.addresses.AsyncAddressesResource.list",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_راو_ريسبونس": "address.resources.addresses.AsyncAddressesResource.with_raw_response",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_راو_ريسبونس_2": "address.resources.addresses.AsyncAddressesResourceWithRawResponse",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.addresses.AsyncAddressesResource.with_streaming_response",
    "ادريس_ريساورسيس_ادريسيس_اسينك_ادريسيس_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.addresses.AsyncAddressesResourceWithStreamingResponse",
    "ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك": "address.resources.reverse.AsyncReverseResource",
    "ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_جيوكود": "address.resources.reverse.AsyncReverseResource.geocode",
    "ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_راو_ريسبونس": "address.resources.reverse.AsyncReverseResource.with_raw_response",
    "ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_راو_ريسبونس_2": "address.resources.reverse.AsyncReverseResourceWithRawResponse",
    "ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.reverse.AsyncReverseResource.with_streaming_response",
    "ادريس_ريساورسيس_اعكس_اسينك_اعكس_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.reverse.AsyncReverseResourceWithStreamingResponse",
    "ادريس_ريساورسيس_اعكس_اعكس_ريساورك": "address.resources.reverse.ReverseResource",
    "ادريس_ريساورسيس_اعكس_اعكس_ريساورك_جيوكود": "address.resources.reverse.ReverseResource.geocode",
    "ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_راو_ريسبونس": "address.resources.reverse.ReverseResource.with_raw_response",
    "ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_راو_ريسبونس_2": "address.resources.reverse.ReverseResourceWithRawResponse",
    "ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.reverse.ReverseResource.with_streaming_response",
    "ادريس_ريساورسيس_اعكس_اعكس_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.reverse.ReverseResourceWithStreamingResponse",
    "ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك": "address.resources.challenge.AsyncChallengeResource",
    "ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ريتريف": "address.resources.challenge.AsyncChallengeResource.retrieve",
    "ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_راو_ريسبونس": "address.resources.challenge.AsyncChallengeResource.with_raw_response",
    "ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_راو_ريسبونس_2": "address.resources.challenge.AsyncChallengeResourceWithRawResponse",
    "ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.challenge.AsyncChallengeResource.with_streaming_response",
    "ادريس_ريساورسيس_تشالينج_اسينك_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.challenge.AsyncChallengeResourceWithStreamingResponse",
    "ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك": "address.resources.challenge.ChallengeResource",
    "ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ريتريف": "address.resources.challenge.ChallengeResource.retrieve",
    "ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_راو_ريسبونس": "address.resources.challenge.ChallengeResource.with_raw_response",
    "ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_راو_ريسبونس_2": "address.resources.challenge.ChallengeResourceWithRawResponse",
    "ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.challenge.ChallengeResource.with_streaming_response",
    "ادريس_ريساورسيس_تشالينج_تشالينج_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.challenge.ChallengeResourceWithStreamingResponse",
    "ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك": "address.resources.request_key.AsyncRequestKeyResource",
    "ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_إنشاء": "address.resources.request_key.AsyncRequestKeyResource.create",
    "ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس": "address.resources.request_key.AsyncRequestKeyResource.with_raw_response",
    "ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس_2": "address.resources.request_key.AsyncRequestKeyResourceWithRawResponse",
    "ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.request_key.AsyncRequestKeyResource.with_streaming_response",
    "ادريس_ريساورسيس_ريكويست_مفتاح_اسينك_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.request_key.AsyncRequestKeyResourceWithStreamingResponse",
    "ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك": "address.resources.request_key.RequestKeyResource",
    "ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_إنشاء": "address.resources.request_key.RequestKeyResource.create",
    "ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس": "address.resources.request_key.RequestKeyResource.with_raw_response",
    "ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_راو_ريسبونس_2": "address.resources.request_key.RequestKeyResourceWithRawResponse",
    "ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.request_key.RequestKeyResource.with_streaming_response",
    "ادريس_ريساورسيس_ريكويست_مفتاح_ريكويست_مفتاح_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.request_key.RequestKeyResourceWithStreamingResponse",
    "ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك": "address.resources.search.AsyncSearchResource",
    "ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_كويري": "address.resources.search.AsyncSearchResource.query",
    "ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_راو_ريسبونس": "address.resources.search.AsyncSearchResource.with_raw_response",
    "ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_راو_ريسبونس_2": "address.resources.search.AsyncSearchResourceWithRawResponse",
    "ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.search.AsyncSearchResource.with_streaming_response",
    "ادريس_ريساورسيس_سيرتش_اسينك_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.search.AsyncSearchResourceWithStreamingResponse",
    "ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك": "address.resources.search.SearchResource",
    "ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_كويري": "address.resources.search.SearchResource.query",
    "ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_راو_ريسبونس": "address.resources.search.SearchResource.with_raw_response",
    "ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_راو_ريسبونس_2": "address.resources.search.SearchResourceWithRawResponse",
    "ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.search.SearchResource.with_streaming_response",
    "ادريس_ريساورسيس_سيرتش_سيرتش_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.search.SearchResourceWithStreamingResponse",
    "ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك": "address.resources.meta.AsyncMetaResource",
    "ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ريتريف": "address.resources.meta.AsyncMetaResource.retrieve",
    "ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_راو_ريسبونس": "address.resources.meta.AsyncMetaResource.with_raw_response",
    "ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_راو_ريسبونس_2": "address.resources.meta.AsyncMetaResourceWithRawResponse",
    "ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.meta.AsyncMetaResource.with_streaming_response",
    "ادريس_ريساورسيس_ميتا_اسينك_ميتا_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.meta.AsyncMetaResourceWithStreamingResponse",
    "ادريس_ريساورسيس_ميتا_ميتا_ريساورك": "address.resources.meta.MetaResource",
    "ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ريتريف": "address.resources.meta.MetaResource.retrieve",
    "ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_راو_ريسبونس": "address.resources.meta.MetaResource.with_raw_response",
    "ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_راو_ريسبونس_2": "address.resources.meta.MetaResourceWithRawResponse",
    "ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.meta.MetaResource.with_streaming_response",
    "ادريس_ريساورسيس_ميتا_ميتا_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.meta.MetaResourceWithStreamingResponse",
    "ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك": "address.resources.health.AsyncHealthResource",
    "ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_تشيك": "address.resources.health.AsyncHealthResource.check",
    "ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_راو_ريسبونس": "address.resources.health.AsyncHealthResource.with_raw_response",
    "ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_راو_ريسبونس_2": "address.resources.health.AsyncHealthResourceWithRawResponse",
    "ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.health.AsyncHealthResource.with_streaming_response",
    "ادريس_ريساورسيس_هيلث_اسينك_هيلث_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.health.AsyncHealthResourceWithStreamingResponse",
    "ادريس_ريساورسيس_هيلث_هيلث_ريساورك": "address.resources.health.HealthResource",
    "ادريس_ريساورسيس_هيلث_هيلث_ريساورك_تشيك": "address.resources.health.HealthResource.check",
    "ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_راو_ريسبونس": "address.resources.health.HealthResource.with_raw_response",
    "ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_راو_ريسبونس_2": "address.resources.health.HealthResourceWithRawResponse",
    "ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_ستريمينج_ريسبونس": "address.resources.health.HealthResource.with_streaming_response",
    "ادريس_ريساورسيس_هيلث_هيلث_ريساورك_ويث_ستريمينج_ريسبونس_2": "address.resources.health.HealthResourceWithStreamingResponse",
    "ادريس_ريكويست_خيارات": "address.RequestOptions",
    "ادريس_كونفليكت_خطأ": "address.ConflictError",
    "ادريس_معدل_حد_خطأ": "address.RateLimitError",
    "ادريس_ملف_فروم_مسار": "address.file_from_path",
    "ادريس_مهلة": "address.Timeout",
    "ادريس_مهلة_اس_قاموس": "address.Timeout.as_dict",
    "ادريس_نوت_جيفين": "address.NotGiven",
    "ادريس_نوت_فاوند_خطأ": "address.NotFoundError",
    "ادريس_وميت": "address.Omit",
    "ادريس_ونبروسيسابل_ينتيتي_خطأ": "address.UnprocessableEntityError",
    "ادريس_ينتيرنال_سيرفير_خطأ": "address.InternalServerError",
}

ADDRESS_CONSTS = {
    "ادريس_افتراضي_MAX_ريتريس": "address.DEFAULT_MAX_RETRIES",
}

IMPORT_MODULES = ['address', 'address.resources.addresses', 'address.resources.challenge', 'address.resources.health', 'address.resources.meta', 'address.resources.request_key', 'address.resources.reverse', 'address.resources.search', 'address.types.address_list_params', 'address.types.address_list_response', 'address.types.address_retrieve_response', 'address.types.challenge_retrieve_response', 'address.types.get_api_info_response', 'address.types.health_check_response', 'address.types.meta_retrieve_response', 'address.types.request_key_create_params', 'address.types.request_key_create_response', 'address.types.reverse_geocode_params', 'address.types.reverse_geocode_response', 'address.types.search_query_params', 'address.types.search_query_response']
IMPORT_CHECK = r"(?<![\w.])(?:address)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADDRESS_HELP = [
    "# address - مكتبة address للغة APL",
]

_ADDRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _address_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADDRESS_CONSTS:
        return ADDRESS_CONSTS[word]
    if word in ADDRESS_FUNCS:
        return ADDRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADDRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADDRESS_TOKEN.sub(_address_replace, text)

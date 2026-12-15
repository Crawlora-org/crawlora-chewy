from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelChewyVariantsResponseDoc = TypedDict('ModelChewyVariantsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyVariantsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyVariantsResponse = TypedDict('ModelChewyVariantsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'parent_entry_id': NotRequired[str],
    'parent_name': NotRequired[str],
    'parent_part_number': NotRequired[str],
    'parent_url': NotRequired[str],
    'requested_part_number': NotRequired[str],
    'source_url': NotRequired[str],
    'variants': NotRequired[list[ModelChewyProductVariant]],
}, total=False)

ModelChewyProductVariant = TypedDict('ModelChewyProductVariant', {
    'autoship_price': NotRequired[float],
    'currency_code': NotRequired[str],
    'entry_id': NotRequired[str],
    'image_urls': NotRequired[list[str]],
    'in_stock': NotRequired[bool],
    'is_requested': NotRequired[bool],
    'name': NotRequired[str],
    'number_of_units': NotRequired[float],
    'options': NotRequired[list[ModelChewyVariantOption]],
    'part_number': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelChewyVariantOption = TypedDict('ModelChewyVariantOption', {
    'name': NotRequired[str],
    'values': NotRequired[list[str]],
}, total=False)

ModelChewySuggestResponseDoc = TypedDict('ModelChewySuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewySuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewySuggestResponse = TypedDict('ModelChewySuggestResponse', {
    'articles': NotRequired[list[ModelChewySuggestedArticle]],
    'fetched_at': NotRequired[str],
    'redirect_url': NotRequired[str],
    'source_url': NotRequired[str],
    'suggestions': NotRequired[list[ModelChewySuggestion]],
    'term': NotRequired[str],
}, total=False)

ModelChewySuggestion = TypedDict('ModelChewySuggestion', {
    'term': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChewySuggestedArticle = TypedDict('ModelChewySuggestedArticle', {
    'thumbnail_url': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChewySearchResponseDoc = TypedDict('ModelChewySearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewySearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewySearchResponse = TypedDict('ModelChewySearchResponse', {
    'breadcrumbs': NotRequired[list[ModelChewyCategoryBreadcrumb]],
    'count': NotRequired[int],
    'facets': NotRequired[list[ModelChewyCategoryFacet]],
    'fetched_at': NotRequired[str],
    'products': NotRequired[list[ModelChewyCategoryProduct]],
    'query': NotRequired[str],
    'redirect_url': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelChewyCategoryProduct = TypedDict('ModelChewyCategoryProduct', {
    'autoship_discount_pct': NotRequired[str],
    'autoship_price': NotRequired[float],
    'currency_code': NotRequired[str],
    'has_more_choices': NotRequired[bool],
    'image_url': NotRequired[str],
    'in_stock': NotRequired[bool],
    'is_autoship_allowed': NotRequired[bool],
    'is_chewy_exclusive': NotRequired[bool],
    'is_deal': NotRequired[bool],
    'is_new': NotRequired[bool],
    'manufacturer': NotRequired[str],
    'name': NotRequired[str],
    'parent_part_number': NotRequired[str],
    'part_number': NotRequired[str],
    'price': NotRequired[float],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'strike_price': NotRequired[float],
    'thumbnail_urls': NotRequired[list[str]],
    'url': NotRequired[str],
}, total=False)

ModelChewyCategoryFacet = TypedDict('ModelChewyCategoryFacet', {
    'name': NotRequired[str],
    'options': NotRequired[list[ModelChewyCategoryFacetOption]],
    'value': NotRequired[str],
}, total=False)

ModelChewyCategoryFacetOption = TypedDict('ModelChewyCategoryFacetOption', {
    'display_label': NotRequired[str],
    'name': NotRequired[str],
    'product_count': NotRequired[int],
    'url_slug': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelChewyCategoryBreadcrumb = TypedDict('ModelChewyCategoryBreadcrumb', {
    'group_id': NotRequired[str],
    'text': NotRequired[str],
    'url_slug': NotRequired[str],
}, total=False)

ModelChewyProductsResponseDoc = TypedDict('ModelChewyProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyProductsResponse = TypedDict('ModelChewyProductsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'not_found': NotRequired[list[str]],
    'products': NotRequired[list[ModelChewyProductSummary]],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyProductSummary = TypedDict('ModelChewyProductSummary', {
    'brand': NotRequired[str],
    'buyable': NotRequired[bool],
    'currency_code': NotRequired[str],
    'discontinued': NotRequired[bool],
    'gtin': NotRequired[str],
    'image_url': NotRequired[str],
    'in_stock': NotRequired[bool],
    'list_price': NotRequired[float],
    'manufacturer_part_number': NotRequired[str],
    'name': NotRequired[str],
    'on_special': NotRequired[bool],
    'parent_part_number': NotRequired[str],
    'part_number': NotRequired[str],
    'price': NotRequired[float],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'short_description': NotRequired[str],
    'slug': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChewyReviewsResponseDoc = TypedDict('ModelChewyReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyReviewsResponse = TypedDict('ModelChewyReviewsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'part_number': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'reviews': NotRequired[list[ModelChewyReview]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelChewyReview = TypedDict('ModelChewyReview', {
    'contributor_badge': NotRequired[str],
    'helpful_count': NotRequired[int],
    'id': NotRequired[str],
    'incentivized': NotRequired[bool],
    'photo_urls': NotRequired[list[str]],
    'rating': NotRequired[int],
    'submitted_at': NotRequired[str],
    'submitted_by': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelChewyQuestionsResponseDoc = TypedDict('ModelChewyQuestionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyQuestionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyQuestionsResponse = TypedDict('ModelChewyQuestionsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'part_number': NotRequired[str],
    'questions': NotRequired[list[ModelChewyProductQuestion]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelChewyProductQuestion = TypedDict('ModelChewyProductQuestion', {
    'answers': NotRequired[list[ModelChewyAnswer]],
    'answers_total': NotRequired[int],
    'id': NotRequired[str],
    'is_staff_answered': NotRequired[bool],
    'text': NotRequired[str],
}, total=False)

ModelChewyAnswer = TypedDict('ModelChewyAnswer', {
    'helpful_count': NotRequired[int],
    'id': NotRequired[str],
    'is_staff': NotRequired[bool],
    'submitted_at': NotRequired[str],
    'submitted_by': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelChewyProductResponseDoc = TypedDict('ModelChewyProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyProductResponse = TypedDict('ModelChewyProductResponse', {
    'fetched_at': NotRequired[str],
    'product': NotRequired[ModelChewyProduct],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyProduct = TypedDict('ModelChewyProduct', {
    'brand': NotRequired[str],
    'brand_url': NotRequired[str],
    'breadcrumbs': NotRequired[list[ModelChewyProductBreadcrumb]],
    'currency_code': NotRequired[str],
    'description': NotRequired[str],
    'dimensions': NotRequired[str],
    'entry_id': NotRequired[str],
    'icons': NotRequired[list[ModelChewyProductIcon]],
    'images': NotRequired[list[str]],
    'in_stock': NotRequired[bool],
    'max_quantity': NotRequired[int],
    'name': NotRequired[str],
    'parent_entry_id': NotRequired[str],
    'parent_part_number': NotRequired[str],
    'part_number': NotRequired[str],
    'price': NotRequired[float],
    'promotions': NotRequired[list[ModelChewyProductPromotion]],
    'questions': NotRequired[list[ModelChewyProductQuestion]],
    'questions_count': NotRequired[int],
    'rating': NotRequired[float],
    'rating_breakdown': NotRequired[list[ModelChewyProductRatingBreakdown]],
    'rating_count': NotRequired[int],
    'reviews': NotRequired[list[ModelChewyReview]],
    'slug': NotRequired[str],
    'url': NotRequired[str],
    'weight': NotRequired[str],
}, total=False)

ModelChewyProductRatingBreakdown = TypedDict('ModelChewyProductRatingBreakdown', {
    'count': NotRequired[int],
    'percent': NotRequired[float],
    'stars': NotRequired[int],
}, total=False)

ModelChewyProductPromotion = TypedDict('ModelChewyProductPromotion', {
    'id': NotRequired[int],
    'long_description': NotRequired[str],
    'name': NotRequired[str],
    'short_description': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelChewyProductIcon = TypedDict('ModelChewyProductIcon', {
    'image_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelChewyProductBreadcrumb = TypedDict('ModelChewyProductBreadcrumb', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelChewyItemAttributesResponseDoc = TypedDict('ModelChewyItemAttributesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyItemAttributesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyItemAttributesResponse = TypedDict('ModelChewyItemAttributesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelChewyItemAttributes]],
    'not_found': NotRequired[list[str]],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyItemAttributes = TypedDict('ModelChewyItemAttributes', {
    'attributes': NotRequired[list[ModelChewyItemAttribute]],
    'autoship_discount_pct': NotRequired[float],
    'brand': NotRequired[str],
    'bundle_items': NotRequired[list[ModelChewyItemBundleMember]],
    'bundle_title': NotRequired[str],
    'category_group_ids': NotRequired[list[str]],
    'entry_id': NotRequired[str],
    'gtin': NotRequired[str],
    'is_autoship_allowed': NotRequired[bool],
    'is_bundle': NotRequired[bool],
    'is_bundle_multi_sku': NotRequired[bool],
    'is_bundle_same_sku': NotRequired[bool],
    'is_discontinued': NotRequired[bool],
    'is_frozen': NotRequired[bool],
    'is_gift_card': NotRequired[bool],
    'is_pharmaceutical': NotRequired[bool],
    'is_published': NotRequired[bool],
    'is_refrigerated': NotRequired[bool],
    'is_single_tablet': NotRequired[bool],
    'is_vet_diet': NotRequired[bool],
    'merch_class_identifiers': NotRequired[list[str]],
    'name': NotRequired[str],
    'part_number': NotRequired[str],
    'preset_frequency': NotRequired[ModelChewyItemFrequency],
}, total=False)

ModelChewyItemFrequency = TypedDict('ModelChewyItemFrequency', {
    'unit': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelChewyItemBundleMember = TypedDict('ModelChewyItemBundleMember', {
    'name': NotRequired[str],
    'part_number': NotRequired[str],
}, total=False)

ModelChewyItemAttribute = TypedDict('ModelChewyItemAttribute', {
    'displayable': NotRequired[bool],
    'group': NotRequired[str],
    'identifier': NotRequired[str],
    'name': NotRequired[str],
    'usage': NotRequired[str],
    'values': NotRequired[list[ModelChewyItemAttributeValue]],
}, total=False)

ModelChewyItemAttributeValue = TypedDict('ModelChewyItemAttributeValue', {
    'id': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

ModelChewyInventoryResponseDoc = TypedDict('ModelChewyInventoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyInventoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyInventoryResponse = TypedDict('ModelChewyInventoryResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelChewyItemInventory]],
    'not_found': NotRequired[list[str]],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyItemInventory = TypedDict('ModelChewyItemInventory', {
    'available_date': NotRequired[str],
    'is_freezer_item': NotRequired[bool],
    'part_number': NotRequired[str],
    'quantity_available_to_site': NotRequired[int],
    'quantity_in_progress': NotRequired[int],
    'quantity_on_hand': NotRequired[int],
    'quantity_reserved': NotRequired[int],
    'status': NotRequired[str],
}, total=False)

ModelChewyGtinLookupResponseDoc = TypedDict('ModelChewyGtinLookupResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyGtinlookupResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyGtinlookupResponse = TypedDict('ModelChewyGtinlookupResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'not_found': NotRequired[list[str]],
    'part_numbers': NotRequired[dict[str, str]],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyFacetsResponseDoc = TypedDict('ModelChewyFacetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyFacetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyFacetsResponse = TypedDict('ModelChewyFacetsResponse', {
    'count': NotRequired[int],
    'facets': NotRequired[list[ModelChewyFacet]],
    'fetched_at': NotRequired[str],
    'group_id': NotRequired[str],
    'query': NotRequired[str],
    'redirect_url': NotRequired[str],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelChewyFacet = TypedDict('ModelChewyFacet', {
    'count': NotRequired[int],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelChewyFacetOption]],
    'value': NotRequired[str],
}, total=False)

ModelChewyFacetOption = TypedDict('ModelChewyFacetOption', {
    'display_label': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'product_count': NotRequired[int],
    'seo_hvf_slug': NotRequired[str],
    'url_slug': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelChewyCategoryResponseDoc = TypedDict('ModelChewyCategoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyCategoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyCategoryResponse = TypedDict('ModelChewyCategoryResponse', {
    'breadcrumbs': NotRequired[list[ModelChewyCategoryBreadcrumb]],
    'content': NotRequired[ModelChewyCategoryContent],
    'count': NotRequired[int],
    'facets': NotRequired[list[ModelChewyCategoryFacet]],
    'fetched_at': NotRequired[str],
    'group_id': NotRequired[str],
    'name': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'products': NotRequired[list[ModelChewyCategoryProduct]],
    'source_url': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelChewyCategoryContent = TypedDict('ModelChewyCategoryContent', {
    'description': NotRequired[str],
    'faqs': NotRequired[list[ModelChewyCategoryFaq]],
    'meta_description': NotRequired[str],
    'other_assets': NotRequired[list[ModelChewyCategoryAsset]],
    'page_title': NotRequired[str],
}, total=False)

ModelChewyCategoryAsset = TypedDict('ModelChewyCategoryAsset', {
    'identifier': NotRequired[str],
    'long_description': NotRequired[str],
    'name': NotRequired[str],
    'sequence': NotRequired[int],
    'short_description': NotRequired[str],
    'usage': NotRequired[str],
}, total=False)

ModelChewyCategoryFaq = TypedDict('ModelChewyCategoryFaq', {
    'answer': NotRequired[str],
    'question': NotRequired[str],
}, total=False)

ModelChewyCategoriesResponseDoc = TypedDict('ModelChewyCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyCategoriesResponse = TypedDict('ModelChewyCategoriesResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'group_id': NotRequired[str],
    'groups': NotRequired[list[ModelChewyCategoryGroup]],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyCategoryGroup = TypedDict('ModelChewyCategoryGroup', {
    'children': NotRequired[list[ModelChewyCategoryGroup]],
    'group_id': NotRequired[str],
    'name': NotRequired[str],
    'short_description': NotRequired[str],
    'thumbnail_url': NotRequired[str],
}, total=False)

ModelChewyBrandsResponseDoc = TypedDict('ModelChewyBrandsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelChewyBrandsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelChewyBrandsResponse = TypedDict('ModelChewyBrandsResponse', {
    'brands': NotRequired[list[ModelChewyBrand]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelChewyBrand = TypedDict('ModelChewyBrand', {
    'catalog_group_id': NotRequired[str],
    'child_brand_ids': NotRequired[list[str]],
    'facet_id': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'long_description': NotRequired[str],
    'name': NotRequired[str],
    'short_description': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ChewyBrandsResponse = ModelChewyBrandsResponseDoc
ChewyBrandsParams = TypedDict('ChewyBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ChewyCategoriesResponse = ModelChewyCategoriesResponseDoc
ChewyCategoriesParams = TypedDict('ChewyCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': NotRequired[str],
    'depth': NotRequired[int],
}, total=False)

ChewyCategoryResponse = ModelChewyCategoryResponseDoc
ChewyCategoryParams = TypedDict('ChewyCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
    'include_content': NotRequired[bool],
}, total=False)

ChewyFacetsResponse = ModelChewyFacetsResponseDoc
ChewyFacetsParams = TypedDict('ChewyFacetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'group_id': NotRequired[str],
    'q': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

ChewyGtinLookupResponse = ModelChewyGtinLookupResponseDoc
ChewyGtinLookupParams = TypedDict('ChewyGtinLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'gtins': Required[str],
}, total=False)

ChewyInventoryResponse = ModelChewyInventoryResponseDoc
ChewyInventoryParams = TypedDict('ChewyInventoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'part_numbers': Required[str],
}, total=False)

ChewyItemAttributesResponse = ModelChewyItemAttributesResponseDoc
ChewyItemAttributesParams = TypedDict('ChewyItemAttributesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'part_numbers': Required[str],
    'group': NotRequired[Literal['DEFINING', 'STANDARD', 'EXTENDED', 'HIDDEN']],
}, total=False)

ChewyProductResponse = ModelChewyProductResponseDoc
ChewyProductParams = TypedDict('ChewyProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

ChewyProductQuestionsResponse = ModelChewyQuestionsResponseDoc
ChewyProductQuestionsParams = TypedDict('ChewyProductQuestionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'answer_limit': NotRequired[int],
}, total=False)

ChewyProductReviewsResponse = ModelChewyReviewsResponseDoc
ChewyProductReviewsParams = TypedDict('ChewyProductReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['MOST_RELEVANT', 'NEWEST', 'OLDEST', 'HIGHEST_RATING', 'LOWEST_RATING', 'PHOTOS']],
    'filter': NotRequired[Literal['POSITIVE', 'NEGATIVE']],
}, total=False)

ChewyProductsResponse = ModelChewyProductsResponseDoc
ChewyProductsParams = TypedDict('ChewyProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'part_numbers': Required[str],
}, total=False)

ChewySearchResponse = ModelChewySearchResponseDoc
ChewySearchParams = TypedDict('ChewySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
}, total=False)

ChewySuggestResponse = ModelChewySuggestResponseDoc
ChewySuggestParams = TypedDict('ChewySuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': NotRequired[str],
}, total=False)

ChewyVariantsResponse = ModelChewyVariantsResponseDoc
ChewyVariantsParams = TypedDict('ChewyVariantsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

class ChewyGroup:
    @overload
    def brands(self, **params: Unpack[ChewyBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[ChewyBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[ChewyBrandsDefaultParams]) -> ChewyBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[ChewyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ChewyCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ChewyCategoriesDefaultParams]) -> ChewyCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[ChewyCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[ChewyCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[ChewyCategoryDefaultParams]) -> ChewyCategoryResponse: ...
    @overload
    def facets(self, **params: Unpack[ChewyFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def facets(self, **params: Unpack[ChewyFacetsTextResponseParams]) -> str: ...
    @overload
    def facets(self, **params: Unpack[ChewyFacetsDefaultParams]) -> ChewyFacetsResponse: ...
    @overload
    def gtin_lookup(self, **params: Unpack[ChewyGtinLookupStreamParams]) -> BinaryIO: ...
    @overload
    def gtin_lookup(self, **params: Unpack[ChewyGtinLookupTextResponseParams]) -> str: ...
    @overload
    def gtin_lookup(self, **params: Unpack[ChewyGtinLookupDefaultParams]) -> ChewyGtinLookupResponse: ...
    @overload
    def inventory(self, **params: Unpack[ChewyInventoryStreamParams]) -> BinaryIO: ...
    @overload
    def inventory(self, **params: Unpack[ChewyInventoryTextResponseParams]) -> str: ...
    @overload
    def inventory(self, **params: Unpack[ChewyInventoryDefaultParams]) -> ChewyInventoryResponse: ...
    @overload
    def item_attributes(self, **params: Unpack[ChewyItemAttributesStreamParams]) -> BinaryIO: ...
    @overload
    def item_attributes(self, **params: Unpack[ChewyItemAttributesTextResponseParams]) -> str: ...
    @overload
    def item_attributes(self, **params: Unpack[ChewyItemAttributesDefaultParams]) -> ChewyItemAttributesResponse: ...
    @overload
    def product(self, **params: Unpack[ChewyProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ChewyProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ChewyProductDefaultParams]) -> ChewyProductResponse: ...
    @overload
    def product_questions(self, **params: Unpack[ChewyProductQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    def product_questions(self, **params: Unpack[ChewyProductQuestionsTextResponseParams]) -> str: ...
    @overload
    def product_questions(self, **params: Unpack[ChewyProductQuestionsDefaultParams]) -> ChewyProductQuestionsResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[ChewyProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[ChewyProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[ChewyProductReviewsDefaultParams]) -> ChewyProductReviewsResponse: ...
    @overload
    def products(self, **params: Unpack[ChewyProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[ChewyProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[ChewyProductsDefaultParams]) -> ChewyProductsResponse: ...
    @overload
    def search(self, **params: Unpack[ChewySearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ChewySearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ChewySearchDefaultParams]) -> ChewySearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[ChewySuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[ChewySuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[ChewySuggestDefaultParams]) -> ChewySuggestResponse: ...
    @overload
    def variants(self, **params: Unpack[ChewyVariantsStreamParams]) -> BinaryIO: ...
    @overload
    def variants(self, **params: Unpack[ChewyVariantsTextResponseParams]) -> str: ...
    @overload
    def variants(self, **params: Unpack[ChewyVariantsDefaultParams]) -> ChewyVariantsResponse: ...

OperationId = Literal[
    'chewy-brands',
    'chewy-categories',
    'chewy-category',
    'chewy-facets',
    'chewy-gtin-lookup',
    'chewy-inventory',
    'chewy-item-attributes',
    'chewy-product',
    'chewy-product-questions',
    'chewy-product-reviews',
    'chewy-products',
    'chewy-search',
    'chewy-suggest',
    'chewy-variants',
]

class CrawloraClient:
    chewy: ChewyGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-brands'],
        params: ChewyBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-categories'],
        params: ChewyCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-category'],
        params: ChewyCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-facets'],
        params: ChewyFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyFacetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-gtin-lookup'],
        params: ChewyGtinLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyGtinLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-inventory'],
        params: ChewyInventoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyInventoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-item-attributes'],
        params: ChewyItemAttributesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyItemAttributesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-product'],
        params: ChewyProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-product-questions'],
        params: ChewyProductQuestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductQuestionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-product-reviews'],
        params: ChewyProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-products'],
        params: ChewyProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-search'],
        params: ChewySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-suggest'],
        params: ChewySuggestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewySuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['chewy-variants'],
        params: ChewyVariantsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyVariantsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-brands'],
        params: ChewyBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-categories'],
        params: ChewyCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-category'],
        params: ChewyCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-facets'],
        params: ChewyFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyFacetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-gtin-lookup'],
        params: ChewyGtinLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyGtinLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-inventory'],
        params: ChewyInventoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyInventoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-item-attributes'],
        params: ChewyItemAttributesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyItemAttributesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-product'],
        params: ChewyProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-product-questions'],
        params: ChewyProductQuestionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductQuestionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-product-reviews'],
        params: ChewyProductReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-products'],
        params: ChewyProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-search'],
        params: ChewySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-suggest'],
        params: ChewySuggestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewySuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['chewy-variants'],
        params: ChewyVariantsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ChewyVariantsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ChewyClient(CrawloraClient):
    def __enter__(self) -> ChewyClient: ...
    @overload
    def brands(self, **params: Unpack[ChewyBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[ChewyBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[ChewyBrandsDefaultParams]) -> ChewyBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[ChewyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[ChewyCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[ChewyCategoriesDefaultParams]) -> ChewyCategoriesResponse: ...
    @overload
    def category(self, **params: Unpack[ChewyCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def category(self, **params: Unpack[ChewyCategoryTextResponseParams]) -> str: ...
    @overload
    def category(self, **params: Unpack[ChewyCategoryDefaultParams]) -> ChewyCategoryResponse: ...
    @overload
    def facets(self, **params: Unpack[ChewyFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def facets(self, **params: Unpack[ChewyFacetsTextResponseParams]) -> str: ...
    @overload
    def facets(self, **params: Unpack[ChewyFacetsDefaultParams]) -> ChewyFacetsResponse: ...
    @overload
    def gtin_lookup(self, **params: Unpack[ChewyGtinLookupStreamParams]) -> BinaryIO: ...
    @overload
    def gtin_lookup(self, **params: Unpack[ChewyGtinLookupTextResponseParams]) -> str: ...
    @overload
    def gtin_lookup(self, **params: Unpack[ChewyGtinLookupDefaultParams]) -> ChewyGtinLookupResponse: ...
    @overload
    def inventory(self, **params: Unpack[ChewyInventoryStreamParams]) -> BinaryIO: ...
    @overload
    def inventory(self, **params: Unpack[ChewyInventoryTextResponseParams]) -> str: ...
    @overload
    def inventory(self, **params: Unpack[ChewyInventoryDefaultParams]) -> ChewyInventoryResponse: ...
    @overload
    def item_attributes(self, **params: Unpack[ChewyItemAttributesStreamParams]) -> BinaryIO: ...
    @overload
    def item_attributes(self, **params: Unpack[ChewyItemAttributesTextResponseParams]) -> str: ...
    @overload
    def item_attributes(self, **params: Unpack[ChewyItemAttributesDefaultParams]) -> ChewyItemAttributesResponse: ...
    @overload
    def product(self, **params: Unpack[ChewyProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[ChewyProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[ChewyProductDefaultParams]) -> ChewyProductResponse: ...
    @overload
    def product_questions(self, **params: Unpack[ChewyProductQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    def product_questions(self, **params: Unpack[ChewyProductQuestionsTextResponseParams]) -> str: ...
    @overload
    def product_questions(self, **params: Unpack[ChewyProductQuestionsDefaultParams]) -> ChewyProductQuestionsResponse: ...
    @overload
    def product_reviews(self, **params: Unpack[ChewyProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def product_reviews(self, **params: Unpack[ChewyProductReviewsTextResponseParams]) -> str: ...
    @overload
    def product_reviews(self, **params: Unpack[ChewyProductReviewsDefaultParams]) -> ChewyProductReviewsResponse: ...
    @overload
    def products(self, **params: Unpack[ChewyProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[ChewyProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[ChewyProductsDefaultParams]) -> ChewyProductsResponse: ...
    @overload
    def search(self, **params: Unpack[ChewySearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ChewySearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ChewySearchDefaultParams]) -> ChewySearchResponse: ...
    @overload
    def suggest(self, **params: Unpack[ChewySuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[ChewySuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[ChewySuggestDefaultParams]) -> ChewySuggestResponse: ...
    @overload
    def variants(self, **params: Unpack[ChewyVariantsStreamParams]) -> BinaryIO: ...
    @overload
    def variants(self, **params: Unpack[ChewyVariantsTextResponseParams]) -> str: ...
    @overload
    def variants(self, **params: Unpack[ChewyVariantsDefaultParams]) -> ChewyVariantsResponse: ...

class AsyncChewyClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncChewyClient: ...
    chewy: _AsyncChewyGroup
    @overload
    async def brands(self, **params: Unpack[ChewyBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[ChewyBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[ChewyBrandsDefaultParams]) -> ChewyBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[ChewyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ChewyCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ChewyCategoriesDefaultParams]) -> ChewyCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[ChewyCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[ChewyCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[ChewyCategoryDefaultParams]) -> ChewyCategoryResponse: ...
    @overload
    async def facets(self, **params: Unpack[ChewyFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def facets(self, **params: Unpack[ChewyFacetsTextResponseParams]) -> str: ...
    @overload
    async def facets(self, **params: Unpack[ChewyFacetsDefaultParams]) -> ChewyFacetsResponse: ...
    @overload
    async def gtin_lookup(self, **params: Unpack[ChewyGtinLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def gtin_lookup(self, **params: Unpack[ChewyGtinLookupTextResponseParams]) -> str: ...
    @overload
    async def gtin_lookup(self, **params: Unpack[ChewyGtinLookupDefaultParams]) -> ChewyGtinLookupResponse: ...
    @overload
    async def inventory(self, **params: Unpack[ChewyInventoryStreamParams]) -> BinaryIO: ...
    @overload
    async def inventory(self, **params: Unpack[ChewyInventoryTextResponseParams]) -> str: ...
    @overload
    async def inventory(self, **params: Unpack[ChewyInventoryDefaultParams]) -> ChewyInventoryResponse: ...
    @overload
    async def item_attributes(self, **params: Unpack[ChewyItemAttributesStreamParams]) -> BinaryIO: ...
    @overload
    async def item_attributes(self, **params: Unpack[ChewyItemAttributesTextResponseParams]) -> str: ...
    @overload
    async def item_attributes(self, **params: Unpack[ChewyItemAttributesDefaultParams]) -> ChewyItemAttributesResponse: ...
    @overload
    async def product(self, **params: Unpack[ChewyProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ChewyProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ChewyProductDefaultParams]) -> ChewyProductResponse: ...
    @overload
    async def product_questions(self, **params: Unpack[ChewyProductQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_questions(self, **params: Unpack[ChewyProductQuestionsTextResponseParams]) -> str: ...
    @overload
    async def product_questions(self, **params: Unpack[ChewyProductQuestionsDefaultParams]) -> ChewyProductQuestionsResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[ChewyProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[ChewyProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[ChewyProductReviewsDefaultParams]) -> ChewyProductReviewsResponse: ...
    @overload
    async def products(self, **params: Unpack[ChewyProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[ChewyProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[ChewyProductsDefaultParams]) -> ChewyProductsResponse: ...
    @overload
    async def search(self, **params: Unpack[ChewySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ChewySearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ChewySearchDefaultParams]) -> ChewySearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[ChewySuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[ChewySuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[ChewySuggestDefaultParams]) -> ChewySuggestResponse: ...
    @overload
    async def variants(self, **params: Unpack[ChewyVariantsStreamParams]) -> BinaryIO: ...
    @overload
    async def variants(self, **params: Unpack[ChewyVariantsTextResponseParams]) -> str: ...
    @overload
    async def variants(self, **params: Unpack[ChewyVariantsDefaultParams]) -> ChewyVariantsResponse: ...

class _AsyncChewyGroup:
    @overload
    async def brands(self, **params: Unpack[ChewyBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[ChewyBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[ChewyBrandsDefaultParams]) -> ChewyBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[ChewyCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[ChewyCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[ChewyCategoriesDefaultParams]) -> ChewyCategoriesResponse: ...
    @overload
    async def category(self, **params: Unpack[ChewyCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def category(self, **params: Unpack[ChewyCategoryTextResponseParams]) -> str: ...
    @overload
    async def category(self, **params: Unpack[ChewyCategoryDefaultParams]) -> ChewyCategoryResponse: ...
    @overload
    async def facets(self, **params: Unpack[ChewyFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def facets(self, **params: Unpack[ChewyFacetsTextResponseParams]) -> str: ...
    @overload
    async def facets(self, **params: Unpack[ChewyFacetsDefaultParams]) -> ChewyFacetsResponse: ...
    @overload
    async def gtin_lookup(self, **params: Unpack[ChewyGtinLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def gtin_lookup(self, **params: Unpack[ChewyGtinLookupTextResponseParams]) -> str: ...
    @overload
    async def gtin_lookup(self, **params: Unpack[ChewyGtinLookupDefaultParams]) -> ChewyGtinLookupResponse: ...
    @overload
    async def inventory(self, **params: Unpack[ChewyInventoryStreamParams]) -> BinaryIO: ...
    @overload
    async def inventory(self, **params: Unpack[ChewyInventoryTextResponseParams]) -> str: ...
    @overload
    async def inventory(self, **params: Unpack[ChewyInventoryDefaultParams]) -> ChewyInventoryResponse: ...
    @overload
    async def item_attributes(self, **params: Unpack[ChewyItemAttributesStreamParams]) -> BinaryIO: ...
    @overload
    async def item_attributes(self, **params: Unpack[ChewyItemAttributesTextResponseParams]) -> str: ...
    @overload
    async def item_attributes(self, **params: Unpack[ChewyItemAttributesDefaultParams]) -> ChewyItemAttributesResponse: ...
    @overload
    async def product(self, **params: Unpack[ChewyProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[ChewyProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[ChewyProductDefaultParams]) -> ChewyProductResponse: ...
    @overload
    async def product_questions(self, **params: Unpack[ChewyProductQuestionsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_questions(self, **params: Unpack[ChewyProductQuestionsTextResponseParams]) -> str: ...
    @overload
    async def product_questions(self, **params: Unpack[ChewyProductQuestionsDefaultParams]) -> ChewyProductQuestionsResponse: ...
    @overload
    async def product_reviews(self, **params: Unpack[ChewyProductReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_reviews(self, **params: Unpack[ChewyProductReviewsTextResponseParams]) -> str: ...
    @overload
    async def product_reviews(self, **params: Unpack[ChewyProductReviewsDefaultParams]) -> ChewyProductReviewsResponse: ...
    @overload
    async def products(self, **params: Unpack[ChewyProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[ChewyProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[ChewyProductsDefaultParams]) -> ChewyProductsResponse: ...
    @overload
    async def search(self, **params: Unpack[ChewySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ChewySearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ChewySearchDefaultParams]) -> ChewySearchResponse: ...
    @overload
    async def suggest(self, **params: Unpack[ChewySuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[ChewySuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[ChewySuggestDefaultParams]) -> ChewySuggestResponse: ...
    @overload
    async def variants(self, **params: Unpack[ChewyVariantsStreamParams]) -> BinaryIO: ...
    @overload
    async def variants(self, **params: Unpack[ChewyVariantsTextResponseParams]) -> str: ...
    @overload
    async def variants(self, **params: Unpack[ChewyVariantsDefaultParams]) -> ChewyVariantsResponse: ...

ChewyBrandsDefaultParams = TypedDict('ChewyBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ChewyBrandsTextResponseParams = TypedDict('ChewyBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ChewyBrandsStreamParams = TypedDict('ChewyBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ChewyCategoriesDefaultParams = TypedDict('ChewyCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': NotRequired[str],
    'depth': NotRequired[int],
}, total=False)

ChewyCategoriesTextResponseParams = TypedDict('ChewyCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': NotRequired[str],
    'depth': NotRequired[int],
}, total=False)

ChewyCategoriesStreamParams = TypedDict('ChewyCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': NotRequired[str],
    'depth': NotRequired[int],
}, total=False)

ChewyCategoryDefaultParams = TypedDict('ChewyCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
    'include_content': NotRequired[bool],
}, total=False)

ChewyCategoryTextResponseParams = TypedDict('ChewyCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
    'include_content': NotRequired[bool],
}, total=False)

ChewyCategoryStreamParams = TypedDict('ChewyCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
    'include_content': NotRequired[bool],
}, total=False)

ChewyFacetsDefaultParams = TypedDict('ChewyFacetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'group_id': NotRequired[str],
    'q': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

ChewyFacetsTextResponseParams = TypedDict('ChewyFacetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'group_id': NotRequired[str],
    'q': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

ChewyFacetsStreamParams = TypedDict('ChewyFacetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'group_id': NotRequired[str],
    'q': NotRequired[str],
    'filter': NotRequired[list[str]],
}, total=False)

ChewyGtinLookupDefaultParams = TypedDict('ChewyGtinLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'gtins': Required[str],
}, total=False)

ChewyGtinLookupTextResponseParams = TypedDict('ChewyGtinLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'gtins': Required[str],
}, total=False)

ChewyGtinLookupStreamParams = TypedDict('ChewyGtinLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'gtins': Required[str],
}, total=False)

ChewyInventoryDefaultParams = TypedDict('ChewyInventoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'part_numbers': Required[str],
}, total=False)

ChewyInventoryTextResponseParams = TypedDict('ChewyInventoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'part_numbers': Required[str],
}, total=False)

ChewyInventoryStreamParams = TypedDict('ChewyInventoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'part_numbers': Required[str],
}, total=False)

ChewyItemAttributesDefaultParams = TypedDict('ChewyItemAttributesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'part_numbers': Required[str],
    'group': NotRequired[Literal['DEFINING', 'STANDARD', 'EXTENDED', 'HIDDEN']],
}, total=False)

ChewyItemAttributesTextResponseParams = TypedDict('ChewyItemAttributesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'part_numbers': Required[str],
    'group': NotRequired[Literal['DEFINING', 'STANDARD', 'EXTENDED', 'HIDDEN']],
}, total=False)

ChewyItemAttributesStreamParams = TypedDict('ChewyItemAttributesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'part_numbers': Required[str],
    'group': NotRequired[Literal['DEFINING', 'STANDARD', 'EXTENDED', 'HIDDEN']],
}, total=False)

ChewyProductDefaultParams = TypedDict('ChewyProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

ChewyProductTextResponseParams = TypedDict('ChewyProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

ChewyProductStreamParams = TypedDict('ChewyProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

ChewyProductQuestionsDefaultParams = TypedDict('ChewyProductQuestionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'answer_limit': NotRequired[int],
}, total=False)

ChewyProductQuestionsTextResponseParams = TypedDict('ChewyProductQuestionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'answer_limit': NotRequired[int],
}, total=False)

ChewyProductQuestionsStreamParams = TypedDict('ChewyProductQuestionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'answer_limit': NotRequired[int],
}, total=False)

ChewyProductReviewsDefaultParams = TypedDict('ChewyProductReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['MOST_RELEVANT', 'NEWEST', 'OLDEST', 'HIGHEST_RATING', 'LOWEST_RATING', 'PHOTOS']],
    'filter': NotRequired[Literal['POSITIVE', 'NEGATIVE']],
}, total=False)

ChewyProductReviewsTextResponseParams = TypedDict('ChewyProductReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['MOST_RELEVANT', 'NEWEST', 'OLDEST', 'HIGHEST_RATING', 'LOWEST_RATING', 'PHOTOS']],
    'filter': NotRequired[Literal['POSITIVE', 'NEGATIVE']],
}, total=False)

ChewyProductReviewsStreamParams = TypedDict('ChewyProductReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
    'sort': NotRequired[Literal['MOST_RELEVANT', 'NEWEST', 'OLDEST', 'HIGHEST_RATING', 'LOWEST_RATING', 'PHOTOS']],
    'filter': NotRequired[Literal['POSITIVE', 'NEGATIVE']],
}, total=False)

ChewyProductsDefaultParams = TypedDict('ChewyProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'part_numbers': Required[str],
}, total=False)

ChewyProductsTextResponseParams = TypedDict('ChewyProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'part_numbers': Required[str],
}, total=False)

ChewyProductsStreamParams = TypedDict('ChewyProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'part_numbers': Required[str],
}, total=False)

ChewySearchDefaultParams = TypedDict('ChewySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
}, total=False)

ChewySearchTextResponseParams = TypedDict('ChewySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
}, total=False)

ChewySearchStreamParams = TypedDict('ChewySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'page': NotRequired[int],
    'sort': NotRequired[Literal['byRelevance', 'byNewest', 'byPopularity', 'byLowestPrice', 'byHighestPrice', 'byRating', 'byRatingCount']],
    'filter': NotRequired[list[str]],
}, total=False)

ChewySuggestDefaultParams = TypedDict('ChewySuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': NotRequired[str],
}, total=False)

ChewySuggestTextResponseParams = TypedDict('ChewySuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': NotRequired[str],
}, total=False)

ChewySuggestStreamParams = TypedDict('ChewySuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': NotRequired[str],
}, total=False)

ChewyVariantsDefaultParams = TypedDict('ChewyVariantsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

ChewyVariantsTextResponseParams = TypedDict('ChewyVariantsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

ChewyVariantsStreamParams = TypedDict('ChewyVariantsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

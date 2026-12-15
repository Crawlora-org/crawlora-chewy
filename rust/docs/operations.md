# Crawlora Chewy Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `14`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chewy | `chewy.brands` | `chewy-brands` | `GET /chewy/brands` | `page` (query i64)<br>`limit` (query i64)<br>`name` (query String) | `ApiKeyAuth` | `ChewyBrandsResponse` |  |
| chewy | `chewy.categories` | `chewy-categories` | `GET /chewy/categories` | `group_id` (query String)<br>`depth` (query i64) | `ApiKeyAuth` | `ChewyCategoriesResponse` |  |
| chewy | `chewy.category` | `chewy-category` | `GET /chewy/category` | `group_id` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{byRelevance, byNewest, byPopularity, byLowestPrice, byHighestPrice, byRating, byRatingCount})<br>`filter` (query Vec<String>)<br>`include_content` (query bool) | `ApiKeyAuth` | `ChewyCategoryResponse` |  |
| chewy | `chewy.facets` | `chewy-facets` | `GET /chewy/facets` | `group_id` (query String)<br>`q` (query String)<br>`filter` (query Vec<String>) | `ApiKeyAuth` | `ChewyFacetsResponse` |  |
| chewy | `chewy.gtin_lookup` | `chewy-gtin-lookup` | `GET /chewy/gtin-lookup` | `gtins` (query String required) | `ApiKeyAuth` | `ChewyGtinLookupResponse` |  |
| chewy | `chewy.inventory` | `chewy-inventory` | `GET /chewy/inventory` | `part_numbers` (query String required) | `ApiKeyAuth` | `ChewyInventoryResponse` |  |
| chewy | `chewy.item_attributes` | `chewy-item-attributes` | `GET /chewy/item-attributes` | `part_numbers` (query String required)<br>`group` (query String enum{DEFINING, STANDARD, EXTENDED, HIDDEN}) | `ApiKeyAuth` | `ChewyItemAttributesResponse` |  |
| chewy | `chewy.product` | `chewy-product` | `GET /chewy/product` | `id` (query String required) | `ApiKeyAuth` | `ChewyProductResponse` |  |
| chewy | `chewy.product_questions` | `chewy-product-questions` | `GET /chewy/product-questions` | `id` (query String required)<br>`page` (query i64)<br>`limit` (query i64)<br>`answer_limit` (query i64) | `ApiKeyAuth` | `ChewyProductQuestionsResponse` |  |
| chewy | `chewy.product_reviews` | `chewy-product-reviews` | `GET /chewy/product-reviews` | `id` (query String required)<br>`page` (query i64)<br>`limit` (query i64)<br>`sort` (query String enum{MOST_RELEVANT, NEWEST, OLDEST, HIGHEST_RATING, LOWEST_RATING, PHOTOS})<br>`filter` (query String enum{POSITIVE, NEGATIVE}) | `ApiKeyAuth` | `ChewyProductReviewsResponse` |  |
| chewy | `chewy.products` | `chewy-products` | `GET /chewy/products` | `part_numbers` (query String required) | `ApiKeyAuth` | `ChewyProductsResponse` |  |
| chewy | `chewy.search` | `chewy-search` | `GET /chewy/search` | `q` (query String required)<br>`page` (query i64)<br>`sort` (query String enum{byRelevance, byNewest, byPopularity, byLowestPrice, byHighestPrice, byRating, byRatingCount})<br>`filter` (query Vec<String>) | `ApiKeyAuth` | `ChewySearchResponse` |  |
| chewy | `chewy.suggest` | `chewy-suggest` | `GET /chewy/suggest` | `term` (query String) | `ApiKeyAuth` | `ChewySuggestResponse` |  |
| chewy | `chewy.variants` | `chewy-variants` | `GET /chewy/variants` | `id` (query String required) | `ApiKeyAuth` | `ChewyVariantsResponse` |  |

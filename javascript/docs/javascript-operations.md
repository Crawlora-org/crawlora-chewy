# Crawlora Chewy JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `14`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chewy | `chewy.brands` | `chewy-brands` | `GET /chewy/brands` | `page` (query number)<br>`limit` (query number)<br>`name` (query string) | `ApiKeyAuth` | `ChewyBrandsResponse` |  |
| chewy | `chewy.categories` | `chewy-categories` | `GET /chewy/categories` | `group_id` (query string)<br>`depth` (query number) | `ApiKeyAuth` | `ChewyCategoriesResponse` |  |
| chewy | `chewy.category` | `chewy-category` | `GET /chewy/category` | `group_id` (query string required)<br>`page` (query number)<br>`sort` (query "byRelevance" \| "byNewest" \| "byPopularity" \| "byLowestPrice" \| "byHighestPrice" \| "byRating" \| "byRatingCount")<br>`filter` (query Array<string>)<br>`include_content` (query boolean) | `ApiKeyAuth` | `ChewyCategoryResponse` |  |
| chewy | `chewy.facets` | `chewy-facets` | `GET /chewy/facets` | `group_id` (query string)<br>`q` (query string)<br>`filter` (query Array<string>) | `ApiKeyAuth` | `ChewyFacetsResponse` |  |
| chewy | `chewy.gtinLookup` | `chewy-gtin-lookup` | `GET /chewy/gtin-lookup` | `gtins` (query string required) | `ApiKeyAuth` | `ChewyGtinLookupResponse` |  |
| chewy | `chewy.inventory` | `chewy-inventory` | `GET /chewy/inventory` | `part_numbers` (query string required) | `ApiKeyAuth` | `ChewyInventoryResponse` |  |
| chewy | `chewy.itemAttributes` | `chewy-item-attributes` | `GET /chewy/item-attributes` | `part_numbers` (query string required)<br>`group` (query "DEFINING" \| "STANDARD" \| "EXTENDED" \| "HIDDEN") | `ApiKeyAuth` | `ChewyItemAttributesResponse` |  |
| chewy | `chewy.product` | `chewy-product` | `GET /chewy/product` | `id` (query string required) | `ApiKeyAuth` | `ChewyProductResponse` |  |
| chewy | `chewy.productQuestions` | `chewy-product-questions` | `GET /chewy/product-questions` | `id` (query string required)<br>`page` (query number)<br>`limit` (query number)<br>`answer_limit` (query number) | `ApiKeyAuth` | `ChewyProductQuestionsResponse` |  |
| chewy | `chewy.productReviews` | `chewy-product-reviews` | `GET /chewy/product-reviews` | `id` (query string required)<br>`page` (query number)<br>`limit` (query number)<br>`sort` (query "MOST_RELEVANT" \| "NEWEST" \| "OLDEST" \| "HIGHEST_RATING" \| "LOWEST_RATING" \| "PHOTOS")<br>`filter` (query "POSITIVE" \| "NEGATIVE") | `ApiKeyAuth` | `ChewyProductReviewsResponse` |  |
| chewy | `chewy.products` | `chewy-products` | `GET /chewy/products` | `part_numbers` (query string required) | `ApiKeyAuth` | `ChewyProductsResponse` |  |
| chewy | `chewy.search` | `chewy-search` | `GET /chewy/search` | `q` (query string required)<br>`page` (query number)<br>`sort` (query "byRelevance" \| "byNewest" \| "byPopularity" \| "byLowestPrice" \| "byHighestPrice" \| "byRating" \| "byRatingCount")<br>`filter` (query Array<string>) | `ApiKeyAuth` | `ChewySearchResponse` |  |
| chewy | `chewy.suggest` | `chewy-suggest` | `GET /chewy/suggest` | `term` (query string) | `ApiKeyAuth` | `ChewySuggestResponse` |  |
| chewy | `chewy.variants` | `chewy-variants` | `GET /chewy/variants` | `id` (query string required) | `ApiKeyAuth` | `ChewyVariantsResponse` |  |

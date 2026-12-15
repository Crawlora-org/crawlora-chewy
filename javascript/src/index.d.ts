import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class ChewyClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  brands(params?: OperationParamsMap["chewy-brands"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["chewy-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["chewy-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  facets(params?: OperationParamsMap["chewy-facets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  gtinLookup(params: OperationParamsMap["chewy-gtin-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  inventory(params: OperationParamsMap["chewy-inventory"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemAttributes(params: OperationParamsMap["chewy-item-attributes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["chewy-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productQuestions(params: OperationParamsMap["chewy-product-questions"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productReviews(params: OperationParamsMap["chewy-product-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  products(params: OperationParamsMap["chewy-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["chewy-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params?: OperationParamsMap["chewy-suggest"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  variants(params: OperationParamsMap["chewy-variants"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  brands(params?: OperationParamsMap["chewy-brands"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["chewy-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["chewy-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  facets(params?: OperationParamsMap["chewy-facets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  gtinLookup(params: OperationParamsMap["chewy-gtin-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  inventory(params: OperationParamsMap["chewy-inventory"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemAttributes(params: OperationParamsMap["chewy-item-attributes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["chewy-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productQuestions(params: OperationParamsMap["chewy-product-questions"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productReviews(params: OperationParamsMap["chewy-product-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  products(params: OperationParamsMap["chewy-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["chewy-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params?: OperationParamsMap["chewy-suggest"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  variants(params: OperationParamsMap["chewy-variants"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  brands(...args: OperationRequestArgs<"chewy-brands">): Promise<OperationResponseMap["chewy-brands"]>;
  categories(...args: OperationRequestArgs<"chewy-categories">): Promise<OperationResponseMap["chewy-categories"]>;
  category(...args: OperationRequestArgs<"chewy-category">): Promise<OperationResponseMap["chewy-category"]>;
  facets(...args: OperationRequestArgs<"chewy-facets">): Promise<OperationResponseMap["chewy-facets"]>;
  gtinLookup(...args: OperationRequestArgs<"chewy-gtin-lookup">): Promise<OperationResponseMap["chewy-gtin-lookup"]>;
  inventory(...args: OperationRequestArgs<"chewy-inventory">): Promise<OperationResponseMap["chewy-inventory"]>;
  itemAttributes(...args: OperationRequestArgs<"chewy-item-attributes">): Promise<OperationResponseMap["chewy-item-attributes"]>;
  product(...args: OperationRequestArgs<"chewy-product">): Promise<OperationResponseMap["chewy-product"]>;
  productQuestions(...args: OperationRequestArgs<"chewy-product-questions">): Promise<OperationResponseMap["chewy-product-questions"]>;
  productReviews(...args: OperationRequestArgs<"chewy-product-reviews">): Promise<OperationResponseMap["chewy-product-reviews"]>;
  products(...args: OperationRequestArgs<"chewy-products">): Promise<OperationResponseMap["chewy-products"]>;
  search(...args: OperationRequestArgs<"chewy-search">): Promise<OperationResponseMap["chewy-search"]>;
  suggest(...args: OperationRequestArgs<"chewy-suggest">): Promise<OperationResponseMap["chewy-suggest"]>;
  variants(...args: OperationRequestArgs<"chewy-variants">): Promise<OperationResponseMap["chewy-variants"]>;
}
export { ChewyClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default ChewyClient;

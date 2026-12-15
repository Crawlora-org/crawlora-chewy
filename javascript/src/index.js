import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ChewyClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-chewy-js/0.1.0" });
    this["brands"] = (...args) => this.request("chewy-brands", ...args);
    this["categories"] = (...args) => this.request("chewy-categories", ...args);
    this["category"] = (...args) => this.request("chewy-category", ...args);
    this["facets"] = (...args) => this.request("chewy-facets", ...args);
    this["gtinLookup"] = (...args) => this.request("chewy-gtin-lookup", ...args);
    this["inventory"] = (...args) => this.request("chewy-inventory", ...args);
    this["itemAttributes"] = (...args) => this.request("chewy-item-attributes", ...args);
    this["product"] = (...args) => this.request("chewy-product", ...args);
    this["productQuestions"] = (...args) => this.request("chewy-product-questions", ...args);
    this["productReviews"] = (...args) => this.request("chewy-product-reviews", ...args);
    this["products"] = (...args) => this.request("chewy-products", ...args);
    this["search"] = (...args) => this.request("chewy-search", ...args);
    this["suggest"] = (...args) => this.request("chewy-suggest", ...args);
    this["variants"] = (...args) => this.request("chewy-variants", ...args);
  }
}

export { ChewyClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ChewyClient;

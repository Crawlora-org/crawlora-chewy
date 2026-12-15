import { ChewyClient } from "../src/index.js";

const client = new ChewyClient({ apiKey: "test-key" });
void client.category({"group_id": "sample"});
void client.request("chewy-category", {"group_id": "sample"});
const streamResponse: Promise<Response> = client.request("chewy-category", {"group_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("chewy-category", {"group_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.category({"group_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("chewy-category", {"group_id": "sample", "page": 1, "sort": "byRelevance", "filter": ["sample"], "include_content": true}, { responseType: "text" });
const rawText: Promise<string> = client.request("chewy-category", {"group_id": "sample"}, { responseType: "text" });
void rawText;


void client.brands();
void client.request("chewy-brands");
// @ts-expect-error The selected operation requires its documented params.
void client.category();

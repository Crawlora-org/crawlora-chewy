import { ChewyClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new ChewyClient({ apiKey });

  const search = await client.search({ q: "dog food" });
  console.log("search", search);
  const brands = await client.brands({ limit: 5 });
  console.log("brands", brands);

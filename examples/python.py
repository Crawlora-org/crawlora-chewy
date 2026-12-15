import os

from crawlora_chewy import ChewyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ChewyClient(api_key=api_key) as client:
    search = client.search(q='dog food')
    print('search', search)
    brands = client.brands(limit=5)
    print('brands', brands)

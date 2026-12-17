# Catalogue design

[Back to Torobot](../README.md)

A seller sets a lower and upper price for a product. Torobot needs to keep those bounds consistent even if two edits arrive close together. This edition demonstrates that workflow with a fictional store.

## A conflicting edit

Consider a row with a range of 100 to 200. One tab tries to raise the minimum to 170 while another tries to lower the maximum to 150. Each change looks reasonable against the original row. Applying both unconditionally would invert the range.

```mermaid
sequenceDiagram
    participant A as Tab A
    participant API as FastAPI
    participant DB as MongoDB
    participant B as Tab B
    Note over A,B: Both tabs display 100 to 200
    A->>API: Set minimum to 170
    API->>DB: Update if maximum >= 170
    DB-->>API: Matched one row
    API-->>A: 200, refetch catalogue
    B->>API: Set maximum to 150
    API->>DB: Update if minimum <= 150
    DB-->>API: No match
    API->>DB: Does the product exist?
    DB-->>API: Yes
    API-->>B: 422, reject edit
    Note over DB: Stored range is 170 to 200
```

[The update function](../backend/src/db/snapp_shop/__init__.py) includes the condition in the same single-document write as the price change. If the second tab wins the race, the stored range becomes 100 to 150 and the other edit fails. The later existence check only determines the response code.

When both bounds arrive in a single PATCH, the server compares them together before writing. Equal prices are valid. Setting a field to its current value returns `200` with `modified: 0`.

**Limit.** Two valid changes to the same field can overwrite each other. A version field or an HTTP precondition would be needed to reject stale edits. A failed request leaves the last displayed row in place. If the network fails after the server writes, reload to see the stored result.

## Data ownership and indexing

| Collection | Identity | Purpose |
| --- | --- | --- |
| `user_snapp_markets` | `_id` with a unique username | A panel belongs to an operator |
| `snapp_market_products` | Unique pair of `panel_id` and `pid` | Each product has a title, local icon identifier, product code and two bounds |

The [seed routine](../backend/src/demo.py) uses `$setOnInsert` so restarting the app preserves each saved price. The product index also supports listing a panel in product ID order. The API accepts page numbers starting at 1 and page sizes from 1 to 100. The demo loads up to 100 products from the first panel, then filters and paginates those rows in the browser. Larger shops would need server-side grid pagination.

A FastAPI dependency supplies the demo user. A second dependency looks up the requested panel under that identity before a read or a write. Tests override the identity to exercise a second operator. Anyone who can reach the demo acts as the same user. Keep it on loopback. A deployment for real sellers would need authentication and per-user authorization tied to a verified identity.

## HTTP examples

The original `snappmarket` route prefix remains for compatibility with the frontend. The service only reads and writes local data. Run these examples with the demo started. In Windows PowerShell, use `curl.exe` or the [interactive API](http://127.0.0.1:8000/docs).

```sh
curl -s 'http://127.0.0.1:8000/api/v1/snappmarket/panels'
curl -s 'http://127.0.0.1:8000/api/v1/snappmarket/products?panel_id=studio&page_size=2&page_number=1'
curl -i -X PATCH 'http://127.0.0.1:8000/api/v1/snappmarket/product?panel_id=studio&pid=1001' \
  -H 'Content-Type: application/json' -d '{"min_price":2500000}'
```

| Status | Meaning |
| --- | --- |
| `200` | The requested change was applied or the stored value was already equal |
| `404` | The panel is unavailable to this operator or the product is missing |
| `422` | Empty edit, unknown field, invalid type, invalid bounds or invalid pagination |

The PATCH model accepts only whole tomans from 0 to 999,999,999. It excludes nulls, strings and booleans. A product ID comes from the query string and cannot be changed through the request body.

## Testing

From the root in a Python 3.11 virtual environment, run the API tests with an in-memory MongoDB test double.

```sh
python -m pip install -r backend/requirements-dev.txt
python -m pytest -q backend
```

For the production frontend build, use Node.js 22 and run `npm ci` followed by `npm run build` in `frontend/`. The Dockerfile serves the resulting bundle and the API from the same origin. During development, `npm run dev` proxies `/api` to port 8000.

The [browser test](../tests/browser.py) expects pristine seed values. Run it against a fresh, disposable Compose project with port 8000 free. It changes the first price, checks persistence after reload, tries an invalid change and restores the original value. It also checks search and right-to-left rendering.

```sh
docker compose -p torobot-check up --build --wait
python -m pip install playwright
python -m playwright install chromium --only-shell
python tests/browser.py
docker compose -p torobot-check down
```

The [CI workflow](../.github/workflows/checks.yml) creates a fresh MongoDB instance for each browser run.

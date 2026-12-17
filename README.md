# Torobot

A bilingual product catalogue for editing minimum and maximum prices. Search by product code, edit a price in the grid, then switch between English and right-to-left Persian.

<p>
  <img src="docs/icons/react.svg" width="19" height="19" alt=""> React &nbsp;&nbsp;
  <img src="docs/icons/typescript.svg" width="19" height="19" alt=""> TypeScript &nbsp;&nbsp;
  <img src="docs/icons/fastapi.svg" width="19" height="19" alt=""> FastAPI &nbsp;&nbsp;
  <img src="docs/icons/mongodb.svg" width="19" height="19" alt=""> MongoDB &nbsp;&nbsp;
  <img src="docs/icons/docker.svg" width="19" height="19" alt=""> Docker
</p>

![A valid price edit saves, a minimum above the maximum is rejected, and the catalogue switches to Persian](docs/edit.gif)

[English screenshot](docs/catalogue.png) · [نمای فارسی](docs/rtl.png) · [Design notes](docs/design.md) · [CI checks](https://github.com/alirezaprf/torobot/actions/workflows/checks.yml)

## Try a price edit

From the repository root, start the app and its local MongoDB instance.

```sh
docker compose up --build --wait
```

Open [Torobot](http://127.0.0.1:8000) and find **Echo wireless headphones** (`AUD-201`). Prices are in whole tomans.

1. Double-click **Min price**, enter `2500000` and press Enter. Reload the page. The saved minimum is **2,500,000**.
2. Enter `3000000` in that cell. The maximum is **2,890,000**, so the API rejects the edit and the grid keeps the saved value.
3. Switch to **فارسی**. The layout mirrors, names change to Persian and the same prices appear in Persian numerals.

The demo seeds 12 fictional products. It has one local operator, no login and no connection to a seller account. Edits affect only the local database. Use `docker compose down` to stop the stack. The named volume keeps saved edits.

## What happens when you press Enter?

```mermaid
flowchart LR
    A["AG Grid"] -->|PATCH one field| B["FastAPI"]
    B -->|Validate input| C[("MongoDB")]
    C -->|Range holds| D["200 · reload rows"]
    C -->|Range crossed| E["422 · keep prior value"]
    B -->|Invalid input| E
    classDef ok fill:#e3f6ee,stroke:#278579,color:#11473e
    classDef warn fill:#fff3dd,stroke:#bd8539,color:#6e470e
    class D ok
    class E warn
```

The [grid](frontend/src/pages/SnapShop/components/SnappTable.tsx) submits an edit without mutating its cached row. For a single-bound edit, the [MongoDB update](backend/src/db/snapp_shop/__init__.py) checks the other bound in the write filter. Even if two tabs are editing different prices at the same time, a successful write preserves `min_price ≤ max_price`.

The [design notes](docs/design.md) walk through a conflicting pair of writes, the data model and the limits of the demo.

## Where to look

| Area | Implementation |
| --- | --- |
| Catalogue and feedback | [React and AG Grid](frontend/src/pages/SnapShop) · [TanStack Query and Axios](frontend/src/api/snappshop/index.tsx) |
| API contract | [FastAPI routes](backend/src/snapp_shop/api/endpoints.py) · [Pydantic models](backend/src/models/snapp_market.py) · [Local Swagger UI](http://127.0.0.1:8000/docs) |
| Storage | [Seed data](backend/src/demo.py) · [Panel lookup, pagination and updates](backend/src/db/snapp_shop/__init__.py) |
| Verification | [API tests](backend/tests/test_products.py) · [Playwright browser test](tests/browser.py) · [Run locally](docs/design.md#testing) |

## Project history

I started Torobot in **April 2024** as a marketplace management prototype. The original Persian grid, product lookup, paginated API and inline price updates form the core of this edition.

The public history contains 29 selected snapshots from [April 15](https://github.com/alirezaprf/torobot/commit/e474634b83b2daf409c4969f06baa13fba47c973) through [May 10, 2024](https://github.com/alirezaprf/torobot/commit/4f11de6739940d8d6497e32dfc36e5436c3124d5). They preserve the source dates across the two original projects. These filtered snapshots are partial and may reference modules outside this edition.

The **December 2026** release adds the local demo, English interface, range checks, database index correction, container build and automated tests. The unfinished marketplace integrations and account management remain outside the demo.

[MIT license](LICENSE) · [Icon credits](docs/icons/README.md)

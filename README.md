# Equity Research Workspace

FastAPI + Angular prototype that follows the spec in `instructions.md`: chat with an LLM copilot, edit spreadsheets, fetch news/docs, and compute a Forward Outlook Score (FOS).

## Backend (FastAPI)

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Endpoints (stubbed data sources for now):

- `GET /api/health`
- `POST /api/chat` – orchestrator stub: scrapes mock financials/news/docs, computes FOS, writes to a sheet.
- `GET/POST /api/workbooks` – create/list.
- `POST /api/workbooks/{id}/sheets` – create sheet (templates: empty, equity_overview, valuation_model, comparables).
- `PATCH /api/workbooks/{id}/sheets/{sheet}/range` – write range.
- `POST /api/workbooks/{id}/sheets/{sheet}/read` – read range.
- `POST /api/workbooks/{id}/import` – import `.xlsx`.
- `GET /api/workbooks/{id}/export` – export `.xlsx`.
- `GET /api/news?query=...` – mock news feed.

Key backend files:

- `app/main.py` – FastAPI app + router wiring.
- `app/services/chat_service.py` – chat orchestrator stub, writes sheet + computes FOS.
- `app/services/fos_service.py` – deterministic score calculators.
- `app/services/data_providers.py` – placeholder Finviz/news/docs providers.
- `app/services/workbook_service.py` + `app/utils/sheets.py` – sheet CRUD + A1 range helpers.

## Frontend (Angular)

```bash
cd frontend
npm install   # requires Node + npm; packages are listed in package.json
npm start     # served at http://localhost:4200 with proxy to :8000
```

Structure:

- `src/app/workspace/workspace.component.*` – 3-pane layout wiring chat, sheet grid, FOS, sources.
- `src/app/chat/chat.component.*` – chat UI calling `/api/chat`, emits responses to parent.
- `src/app/sheet/sheet.component.*` – lightweight grid with cell editor using sheet APIs.
- `src/app/fos/fos-panel.component.*` – FOS total + sub-scores.
- `src/app/sources/sources-panel.component.*` – shows citations/news.
- `src/app/news/*` – news feed + filters.
- `src/app/settings/model-config.component.*` – model picker UI.
- `src/app/shared/services/api.service.ts` – API client wrapper.

## Notes / next steps

- Data providers use static mocks; plug in real scrapers (Finviz, Browser Agent, official docs) inside `app/services/data_providers.py`.
- Chat endpoint is deterministic; replace with real OpenRouter calls + tool routing.
- Sheets use SQLite JSON storage and a minimal grid; swap in AG Grid/Handsontable for richer Excel parity and formula support.
- Auth is not implemented (single-user prototype).


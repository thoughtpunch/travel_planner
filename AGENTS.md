# Agent Instructions

Vendor-neutral repository instructions for Antigravity (`agy`), OpenAI Codex, and compatible coding agents.

## Overview

`trip_planner` hosts the **Italy 2026 trip wiki** (Barrett family operational trip reference for September 11–October 15, 2026) backed by SQLite, FastAPI, Alembic, and a Vite frontend in `italy-trip-2026/`. The earlier Multi-Leg Flight Fare Orchestrator (MLFO) backend remains in `app/` and the Phase-2 SPA lives in `web/`.

## Common Commands

- **Install Python deps**: `uv sync --extra dev` (or `mise run install`)
- **Run DB migrations**: `uv run alembic upgrade head` (or `mise run migrate`)
- **Run Python tests**: `uv run pytest` (or `mise run test`)
- **Build Italy wiki frontend**: `cd italy-trip-2026 && npm ci && npm run build` (or `mise run wiki:build`)
- **Serve app locally**: `uv run trip-planner serve` (API on `:8000`; wiki dev server on `:5181` via `cd italy-trip-2026 && npm run dev`)
- **Phase-2 SPA tests/build**: `mise run web:test`, `mise run web:build`

## Key Architecture & Data Invariants

- **Database**: Alembic owns the SQLite schema (`alembic/`). Operational wiki tables include `wiki_traveler`, `wiki_stop`, `wiki_leg`, `wiki_stay`, `wiki_day`, `wiki_itinerary_item`, `activity_option`, `activity_attachment`, `trip_cost`, and `wiki_setting`.
- **Activity & Cost sync**: Each active `activity_option` owns a `trip_cost` row via `trip_cost.activity_id`; updates to either side apply to both in one database transaction.
- **Production (`fly.toml`)**: Configured as `barrett-italy-2026` with a single persistent Fly volume mounted at `/data` for SQLite — do not scale past one Machine without migrating to a network database.
- **OpenSpec**: Project specs and change workflow configuration live in `openspec/config.yaml`, with reusable agent skills under `.agents/skills/`.

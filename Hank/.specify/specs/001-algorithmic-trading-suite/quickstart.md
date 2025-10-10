# Quickstart: Algorithmic Trading Intelligence Suite

**Branch**: `[001-algorithmic-trading-suite]` | **Date**: 2025-10-10

This guide onboards contributors to local development and paper-trading workflows for the Algorithmic Trading Intelligence Suite.

## Prerequisites

- Docker Desktop or Docker Engine 24+
- Docker Compose v2
- Python 3.11 with `uv` or `pipx`
- Node.js 20 LTS with `pnpm` 9+
- `just` task runner (optional but recommended)
- Access credentials for staging market data and sentiment providers (shared via secrets manager)

## Setup Steps

1. **Clone repositories**
   - `git clone https://github.com/canstralian/Hank.git`
   - `cd Hank`
2. **Bootstrap environment**
   - Install backend tooling: `uv sync` (or `uv pip install -r requirements-dev.txt` when materialized)
   - Install frontend tooling: `cd frontend && pnpm install`
3. **Launch infrastructure dependencies**
   - `docker compose up kafka redis postgres iceberg-minio prometheus grafana -d`
   - Seed Kafka topics: `uv run python backend/scripts/bootstrap_streams.py`
4. **Run services**
   - Backend: `just api` (spawns FastAPI services with auto-reload)
   - Pipelines: `just workers` (runs backtester + ML workers)
   - Frontend: `pnpm dev` from `frontend/`
5. **Paper trading sandbox**
   - Export broker sandbox keys: `export BROKER_API_KEY=...`
   - Enable paper trading mode: `just enable-paper-mode`
6. **Run smoke tests**
   - Backend unit tests: `pytest`
   - Frontend component tests: `pnpm test`
   - Contract tests: `just contract-tests`

## Environment Configuration

Create `.env` files per service (templates forthcoming in repository):

```ini
# .env.backend
DATABASE_URL=postgresql+asyncpg://spec:spec@localhost:5432/spec
KAFKA_BROKERS=localhost:19092
REDIS_URL=redis://localhost:6379
ICEBERG_CATALOG_URI=http://localhost:8181
POLYGON_API_KEY=<required>
NEWS_SENTIMENT_API_KEY=<optional>
BROKER_MODE=paper
```

```ini
# .env.frontend
VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000/ws
VITE_FEATURE_FLAGS=strategy-authoring,backtest-analysis
```

## Verification Checklist

- [ ] Market data simulator streaming into Kafka topics `ticks` and `order_book`
- [ ] Strategy Engine service responding at `http://localhost:8000/api/strategies`
- [ ] Backtest run completes via `POST /api/backtests` returning metrics payload
- [ ] Frontend dashboard reachable at `http://localhost:5173`
- [ ] Paper trading execution recorded in audit log table `trade_decisions`
- [ ] Prometheus & Grafana accessible for metrics review

## Troubleshooting

- **Kafka connection errors**: Verify Docker compose stack is running and ports are not in use; check `docker compose logs kafka`.
- **High latency in dev**: Disable debug instrumentation or reduce indicator set in sample strategy.
- **Missing sentiment data**: Ensure API keys loaded; service falls back to cached scores if rate-limited.
- **Backtest failures**: Inspect worker logs for schema mismatches; re-run `just bootstrap-streams` after modifying contracts.

## Next Steps

Follow the `/speckit.plan` roadmap to complete Phase 0 research, then contribute to design artifacts in `data-model.md` and `contracts/`. Submit findings via PRs referencing this spec and update checklists accordingly.

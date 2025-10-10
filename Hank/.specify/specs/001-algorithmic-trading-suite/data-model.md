# Data Model Draft: Algorithmic Trading Intelligence Suite

**Branch**: `[001-algorithmic-trading-suite]` | **Date**: 2025-10-10

## Overview

This document captures canonical entities, relationships, and data contracts referenced in the feature spec. It will evolve through design review and serve as the foundation for API schemas and database migrations.

## Entity Catalog

### Strategy

- **Purpose**: Encapsulates trading logic, signal sources, risk parameters, and deployment metadata.
- **Key Attributes**:
  - `id` (UUID)
  - `name`
  - `version` (semantic, auto-incremented)
  - `status` (draft, validated, paper_trading, live, paused)
  - `graph_definition` (JSON DSL describing indicator/signal nodes and edges)
  - `risk_profile` (position limits, stop rules, capital allocation)
  - `owner_id` (links to user/team)
  - `created_at`, `updated_at`, `published_at`
- **Relationships**:
  - References `SignalSource` (many-to-many) via graph nodes
  - Links to `BacktestRun` (one-to-many)
  - Links to `TradeDecision` (one-to-many)

### BacktestRun

- **Purpose**: Records historical simulation outputs for a strategy configuration.
- **Key Attributes**:
  - `id` (UUID)
  - `strategy_version_id`
  - `data_range_start`, `data_range_end`
  - `granularity` (tick, second, minute)
  - `metrics` (JSON: CAGR, Sharpe, max_drawdown, win_rate, etc.)
  - `equity_curve_uri` (object storage path)
  - `trade_log_uri`
  - `parameters` (slippage model, fees, latency assumptions)
  - `executed_at`
  - `status` (queued, running, succeeded, failed)
- **Relationships**:
  - Belongs to `Strategy`
  - Generates `TradeDecision` snapshots for audit

### SignalSource

- **Purpose**: Represents predictive models or sentiment feeds consumable by strategies.
- **Key Attributes**:
  - `id` (UUID)
  - `type` (price_prediction, sentiment, indicator, external)
  - `name`
  - `version`
  - `data_lineage` (source description, feature set hash)
  - `freshness_sla` (interval)
  - `confidence_score`
  - `serving_endpoint` (for real-time inference)
  - `owner_id`
  - `status` (draft, approved, deprecated)
  - `created_at`, `updated_at`
- **Relationships**:
  - Consumed by `Strategy`
  - Emits `SignalObservation`

### SignalObservation

- **Purpose**: Time series of signal values produced by a `SignalSource`.
- **Key Attributes**:
  - `id` (composite of signal_id + timestamp)
  - `signal_id`
  - `timestamp`
  - `value`
  - `confidence`
  - `metadata` (JSON: feature attribution, sentiment breakdown)
- **Relationships**:
  - Linked to `SignalSource`
  - Referenced by `TradeDecision` for attribution

### TradeDecision

- **Purpose**: Audit record of trade intents and executions.
- **Key Attributes**:
  - `id` (UUID)
  - `strategy_version_id`
  - `timestamp`
  - `instrument`
  - `action` (buy, sell, hold)
  - `quantity`
  - `price`
  - `signal_snapshot` (JSON of contributing signals and weights)
  - `risk_evaluation` (margin usage, VaR estimate, guardrail results)
  - `execution_status` (pending, acknowledged, filled, rejected, partial_fill)
  - `broker_response`
  - `created_at`
- **Relationships**:
  - Belongs to `Strategy`
  - Aggregates `SignalObservation`

### MarketDataEvent

- **Purpose**: Normalized tick/quote data ingested from exchanges.
- **Key Attributes**:
  - `id` (composite of symbol + timestamp + sequence)
  - `symbol`
  - `timestamp`
  - `bid`, `ask`, `last_price`
  - `volume`
  - `source_feed`
  - `latency_ms` (ingest timestamp - event timestamp)
- **Relationships**:
  - Input to `Strategy` evaluation and backtesting pipelines

### User & Role (Access Control)

- **Purpose**: Governs permissions across authoring, deployment, model management, and operations.
- **Key Attributes**:
  - `user_id`, `email`, `team_id`
  - `roles` (strategy_author, operator, model_owner, auditor)
  - `permissions` (fine-grained capabilities)
  - `api_tokens`
  - `last_login`
- **Relationships**:
  - Users own `Strategy`, `SignalSource`
  - Role-based access controls enforced across services

## Data Flow Notes

1. **Market Data → Kafka → Redis/Iceberg**: Ensure schema registry definitions for `MarketDataEvent` with versioning and compatibility rules.
2. **Strategy Evaluation Pipeline**: Combine `MarketDataEvent`, `SignalObservation`, and `Strategy` graph to produce `TradeDecision`. Cache frequently used indicator values in Redis for speed.
3. **Backtest Pipeline**: Replay Iceberg data into the same evaluation engine with deterministic seed configuration. Persist results via `BacktestRun` entity.
4. **ML Signal Workflow**: Raw data → feature store → training job → model registry → inference endpoint → `SignalObservation` stream.
5. **Audit Trail**: All `TradeDecision` records persisted in PostgreSQL with append-only semantics; change data capture to object storage for compliance retention.

## Open Questions

- Do we need partitioned strategy namespaces (per team) to limit blast radius?
- Should `SignalObservation` live in time-series database (e.g., TimescaleDB) instead of PostgreSQL for faster queries?
- What is the retention policy for historical `MarketDataEvent` in Redis cache?
- How do we store and version `graph_definition` to support diffing across strategy revisions?

## Next Steps

- Iterate with platform engineering to finalize physical storage choices (PostgreSQL vs Timescale, Iceberg table partitioning).
- Collaborate with ML team to define feature store contracts and model registry metadata requirements.
- Align with compliance on audit logging retention and immutability guarantees.
- Update this document as entity schemas stabilize and link to formal migrations/contracts in `contracts/`.

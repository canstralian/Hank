# Phase 0 Research Log: Algorithmic Trading Intelligence Suite

**Branch**: `[001-algorithmic-trading-suite]` | **Date**: 2025-10-10

## Objectives

- Validate feasibility and latency characteristics of real-time market data ingestion using Kafka + Python async consumers.
- Assess availability, cost, and contractual constraints for historical tick/minute data sources and sentiment providers.
- Benchmark broker execution APIs for paper trading and production and capture regulatory requirements.
- Establish baseline expectations for ML model performance (price prediction, sentiment scoring) and data freshness.

## Key Questions

1. What market data vendors offer SLA-backed real-time feeds compatible with Kafka ingestion, and what are their licensing restrictions?
2. How much historical tick data (per instrument) is available, and what are the storage/throughput requirements when replaying for backtests?
3. Which broker APIs allow sandbox trading with low-latency acknowledgements, and how do they handle partial fills or rejections?
4. What rate limits, latency, and data formats do sentiment providers expose (news, social media), and how can we normalize them reliably?
5. What model families (gradient boosting, temporal CNN, transformer) provide acceptable accuracy for price direction and can run inference within the latency budget?
6. Which observability stack components (Prometheus, Grafana, OpenTelemetry collector) are required to meet operational excellence principles?

## Experiments & Benchmarks

| ID | Description | Owner | Status | Findings |
|----|-------------|-------|--------|----------|
| EXP-01 | Prototype Kafka ingestion pipeline consuming from Polygon.io WebSocket | TBD | Pending | — |
| EXP-02 | Measure async strategy evaluation latency with 10 indicators + Redis cache | TBD | Pending | — |
| EXP-03 | Run backtest replay of 3 years of minute data on Iceberg using Spark | TBD | Pending | — |
| EXP-04 | Sentiment API integration spike (news + Twitter sample) | TBD | Pending | — |
| EXP-05 | Evaluate broker sandbox (Interactive Brokers vs Alpaca) | TBD | Pending | — |
| EXP-06 | Train baseline LSTM vs Gradient Boosting for price direction prediction | TBD | Pending | — |

## Risks & Mitigations

- **Data Licensing Ambiguity**: Engage vendors early; document allowed redistribution/storage terms. Mitigation: Legal review before finalizing architecture.
- **Latency Overruns**: Design benchmarks to fail fast; plan for Rust or C++ extensions if Python path insufficient. Mitigation: set guardrail budgets in plan.
- **Sentiment Source Reliability**: Multi-source ingestion with circuit breakers; fallback to cached scores. Mitigation: implement sliding freshness window alerts.
- **Execution API Instability**: Maintain multi-broker adapters; add simulated fills for testing. Mitigation: include replay harness in pipeline.

## Deliverables

- Completed experiments with documented results appended to this file.
- Vendor comparison matrix and decision logs.
- Updated risk register stored alongside plan.
- Go/No-Go recommendation for moving into Phase 1.

## Next Actions

1. Assign owners for each experiment and align on completion timeline.
2. Secure short-term API credentials for candidate data and broker providers.
3. Stand up temporary infrastructure (Kafka cluster, Redis, Iceberg table) in sandbox environment for benchmarking.
4. Revisit constitution check after research completion to ensure outputs feed into design documentation.

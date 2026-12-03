# Backend Development & System Design

Learn backend development and system design through hands-on Python projects, component implementation, architecture diagrams, and testing.

## Learning tracks

**Backend development — implement each component.** Build controllers and APIs, services, entities and data models, repositories, and database adapters. Practice testing throughout; add authentication, configuration, background workers, messaging integration, and observability as you progress.

**System design — decide how components work together.** Define component boundaries, data flow, communication through function calls, HTTP or queues, and storage ownership. Extend these foundations with concurrency, retries, duplicate handling, crash recovery, scaling, and deployment topology.

Practice is split into [backend development](00-practice-backend/) and [system design](01-practice-system-design/), with a shared [learning guide](intent.md). The current API, file-storage, and Redis exercises are in the backend track; design exercises will be added separately.

## Folder order

Keep folders at the root: **00–09** for practice tracks, **10–79** for learning topics, and **90–99** for projects. Number topics in steps of 10 to leave room for new ones. Number assignments consecutively within each practice track. Follow the topics below in order and apply them in practice and projects.

## Projects

Each project combines the most important techniques from the topics below.

1. **[REST API](98-project-rest-api/)** — Task CRUD, validation, authentication, PostgreSQL transactions, logging, and integration tests.
2. **[LLM API](99-project-llm-api/)** — Direct chat, queued jobs, Redis, concurrent workers, caching, retries, and provider calls.

**Guide:** [Clean Architecture](clean-architecture.md) — understand routes, use cases, protocols, adapters, and dependency wiring in both projects.

## Setup

Requires Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).

```bash
make sync
make kernel
```

Open a notebook and select **Python (backend-learning)**. Run all notebooks with `make test`.

Each notebook starts with a small example, ends with a production-shaped version, and links to its real project implementation where applicable.

## Topics

### 10 — Python engineering

**Objective:** Write clear Python and separate business logic from implementation details.

- [Basic Python](10-python/basic-python.ipynb) — types, exceptions, data classes, protocols, dependency management, and project structure.

### 20 — HTTP APIs

**Objective:** Build predictable APIs with clear inputs, outputs, errors, and module boundaries.

- [HTTP](20-http-api/http.ipynb) — methods, status codes, headers, and responses.
- [REST](20-http-api/rest.ipynb) — resource-oriented routes and CRUD behavior.
- [Validation](20-http-api/validation.ipynb) — normalization, field limits, and total request limits.
- [Authentication](20-http-api/auth.ipynb) — Argon2, worker-thread hashing, JWTs, and API keys.
- [Dependency injection](20-http-api/di.ipynb) — replaceable dependencies.
- [API errors](20-http-api/api-errors.ipynb) — centralized domain-to-HTTP error mapping.
- [Modular API](20-http-api/modular-api.ipynb) — router, service, repository, and app factory.

### 30 — Databases

**Objective:** Store and query data safely without coupling business logic to persistence details.

- [SQL](30-database/sql.ipynb) — parameters, joins, and read repositories.
- [Schema](30-database/schema.ipynb) — constraints, relationships, and ownership.
- [Transactions](30-database/transactions.ipynb) — request-scoped commit and rollback.
- [Indexes](30-database/indexes.ipynb) — composite indexes and query plans.
- [Migrations](30-database/migrations.ipynb) — versioned schema changes.
- [ORM](30-database/orm.ipynb) — SQLAlchemy models, sessions, and repositories.

### 40 — Async and concurrency

**Objective:** Run independent work concurrently while controlling blocking, time, and shared state.

- [Async and await](40-async/async-await.ipynb) — concurrent I/O through async interfaces.
- [Tasks](40-async/tasks.ipynb) — task creation and structured concurrency.
- [Threads](40-async/threads.ipynb) — wrapping blocking I/O with `to_thread`.
- [Processes](40-async/processes.ipynb) — isolated CPU work through subprocesses.
- [Race conditions](40-async/race.ipynb) — locks and small critical sections.
- [Timeouts](40-async/timeouts.ipynb) — bounded calls and domain-specific failures.

### 50 — Caching and background jobs

**Objective:** Reduce repeated work and process jobs safely with bounded concurrency.

- [Cache aside](50-cache-jobs/cache.ipynb) — namespaced keys and cache failure fallback.
- [Redis](50-cache-jobs/redis.ipynb) — serialization, expiration, deletion, and connection lifecycle.
- [Invalidation](50-cache-jobs/invalidation.ipynb) — removing stale cached data after writes.
- [Queue](50-cache-jobs/queue.ipynb) — job states from enqueue to completion.
- [Kafka](50-cache-jobs/kafka.ipynb) — idempotent publishing, partition keys, manual offsets, and dead letters.
- [RabbitMQ](50-cache-jobs/rabbitmq.ipynb) — durable topology, publisher confirms, prefetch, acknowledgements, and dead letters.
- [Retries](50-cache-jobs/retries.ipynb) — retryable errors and exponential backoff.
- [Idempotency](50-cache-jobs/idempotency.ipynb) — preventing duplicate side effects.
- [Workers](50-cache-jobs/workers.ipynb) — bounded worker pools and clean shutdown.

**Durability lab:** Run `make brokers-up`, follow the optional publish/recreate/consume cells in the Kafka or RabbitMQ notebook, then run `make brokers-down`. `make brokers-reset` deletes the saved messages.

### 60 — Reliability and testing

**Objective:** Make service behavior observable and verify it at the right boundaries.

- [Logging](60-reliability-testing/logging.ipynb) — structured events with request context.
- [Metrics](60-reliability-testing/metrics.ipynb) — counters, durations, and instrumentation boundaries.
- [Health checks](60-reliability-testing/health.ipynb) — separate liveness and readiness.
- [Unit tests](60-reliability-testing/unit-test.ipynb) — fast business tests with in-memory fakes.
- [Integration tests](60-reliability-testing/integration-test.ipynb) — testing HTTP, validation, and storage together.
- [Mocking](60-reliability-testing/mocking.ipynb) — replacing and verifying external dependencies.
- [Fixtures](60-reliability-testing/fixtures.ipynb) — reusable setup with fresh state.

### 70 — Twelve-Factor App

**Objective:** Apply the [Twelve-Factor App](https://12factor.net/) principles so a service is reproducible, portable, scalable, and easier to operate.

A service moves from versioned source to a configured release, then runs as replaceable processes connected to external state and logs. Administrative commands use the same release.

```mermaid
flowchart LR
    Source["1 Codebase<br/>2 Dependencies"] --> Release["3 Config<br/>5 Build, release, run<br/>10 Dev/prod parity"]
    Release --> Processes["6 Processes<br/>7 Port binding<br/>8 Concurrency<br/>9 Disposability"]
    Processes --> Services["4 Backing services<br/>Database · cache · queue"]
    Processes --> Logs["11 Logs"]
    Release --> Admin["12 Admin processes"]
    Admin --> Services
```

The arrows show deployment relationships, not an official implementation order.

1. [Codebase](70-twelve-factor/codebase.ipynb)
2. [Dependencies](70-twelve-factor/dependencies.ipynb)
3. [Config](70-twelve-factor/config.ipynb)
4. Backing services — [Redis](50-cache-jobs/redis.ipynb) · [Queue](50-cache-jobs/queue.ipynb)
5. [Build, release, run](70-twelve-factor/release.ipynb)
6. [Processes](70-twelve-factor/processes.ipynb)
7. [Port binding](70-twelve-factor/port.ipynb)
8. [Concurrency](70-twelve-factor/concurrency.ipynb)
9. [Disposability](70-twelve-factor/disposability.ipynb)
10. [Dev/prod parity](70-twelve-factor/parity.ipynb)
11. [Logs](60-reliability-testing/logging.ipynb)
12. [Admin processes](30-database/migrations.ipynb)

[Open the concise Twelve-Factor index](70-twelve-factor/).

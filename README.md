# Backend Development & System Design

Learn to **implement components**, **design their interactions**, and **operate applications reliably**. Topics live in four learning areas; assignments stay inside their area.

## Outline

1. [Repository structure](#repository-structure)
2. [Assignments](#assignments)
3. [Setup and checks](#setup-and-checks)
4. [Topics and code](#topics-and-code)
5. [Project implementation](#project-implementation)
6. [Planned lessons](#planned-lessons)
7. [Organization and sources](#organization-and-sources)

## Repository structure

```text
01-backend-development/
├── 01-python/
├── 02-http-api/
├── 03-storage/
├── 04-testing/
├── 05-concurrency/
└── practice/
    ├── 01-basic-api/
    ├── 02-file-storage/
    └── 03-redis/
02-software-architecture/
├── 01-clean-architecture/
└── practice/                  # No assignments yet
03-distributed-systems/
├── 01-caching/
├── 02-messaging/
└── 03-failure-recovery/
04-production-engineering/
├── 01-twelve-factor/
└── 02-observability/
90-projects/
scripts/
intent.md
README.md
```

**Topic folders explain; `practice/` folders contain assignments; projects combine areas.** Add each area's practice folder when its first assignment is ready. Number topics and assignments independently within their area, and keep existing numbers stable.

Use the [assignment guide](intent.md) when creating or reviewing exercises. Keep each explanation in one place and link to it from related topics.

## Assignments

Follow these in order. Read the brief, open the code, then copy commands from `practice.sh` one line at a time.

| Assignment | Brief | Code | Checks |
| --- | --- | --- | --- |
| **01 Basic API** | [Assignment](01-backend-development/practice/01-basic-api/assignment.pdf) | [main.py](01-backend-development/practice/01-basic-api/main.py) | [Commands](01-backend-development/practice/01-basic-api/practice.sh) |
| **02 File storage** | [Assignment](01-backend-development/practice/02-file-storage/assignment.pdf) | [API](01-backend-development/practice/02-file-storage/main.py) · [Repository](01-backend-development/practice/02-file-storage/task_repository.py) | [Tests](01-backend-development/practice/02-file-storage/test_task_repository.py) · [Commands](01-backend-development/practice/02-file-storage/practice.sh) |
| **03 Redis — starter** | [Assignment](01-backend-development/practice/03-redis/assignment.pdf) | [main.py](01-backend-development/practice/03-redis/main.py) | [Commands](01-backend-development/practice/03-redis/practice.sh) |

Redis repository methods still need implementation. The other areas do not yet have assignments. Implementation work produces code and tests; design work produces diagrams, decisions, and normal/failure walkthroughs.

## Setup and checks

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/). Run from the repository root:

```bash
make sync
make kernel
make test
uv run python -m unittest discover -s 01-backend-development/practice/02-file-storage -p 'test_*.py'
```

Select **Python (backend-learning)** in notebooks. `make test` executes topic notebooks; the unittest command checks the file-storage assignment.

**Optional broker lab:** run `make brokers-up`, follow the Kafka or RabbitMQ durability cells, then run `make brokers-down`. `make brokers-reset` deletes broker data.

## Topics and code

Each notebook is listed once under its primary learning area. These are existing examples, not a claim that every related assignment is complete. System design spans the four areas.

### 01 — Backend development

| Topic | Existing lessons |
| --- | --- |
| Python | [Basic Python](01-backend-development/01-python/basic-python.ipynb) |
| HTTP APIs | [HTTP](01-backend-development/02-http-api/http.ipynb) · [REST](01-backend-development/02-http-api/rest.ipynb) · [Validation](01-backend-development/02-http-api/validation.ipynb) · [Authentication](01-backend-development/02-http-api/auth.ipynb) · [Dependency injection](01-backend-development/02-http-api/di.ipynb) · [API errors](01-backend-development/02-http-api/api-errors.ipynb) · [Modular API](01-backend-development/02-http-api/modular-api.ipynb) |
| Storage | [SQL](01-backend-development/03-storage/sql.ipynb) · [Schema](01-backend-development/03-storage/schema.ipynb) · [Transactions](01-backend-development/03-storage/transactions.ipynb) · [Indexes](01-backend-development/03-storage/indexes.ipynb) · [Migrations](01-backend-development/03-storage/migrations.ipynb) · [ORM](01-backend-development/03-storage/orm.ipynb) |
| Testing | [Unit tests](01-backend-development/04-testing/unit-test.ipynb) · [Integration tests](01-backend-development/04-testing/integration-test.ipynb) · [Mocking](01-backend-development/04-testing/mocking.ipynb) · [Fixtures](01-backend-development/04-testing/fixtures.ipynb) |
| Concurrency | [Async and await](01-backend-development/05-concurrency/async-await.ipynb) · [Tasks](01-backend-development/05-concurrency/tasks.ipynb) · [Threads](01-backend-development/05-concurrency/threads.ipynb) · [Processes](01-backend-development/05-concurrency/processes.ipynb) · [Race conditions](01-backend-development/05-concurrency/race.ipynb) · [Timeouts](01-backend-development/05-concurrency/timeouts.ipynb) · [Local worker pools](01-backend-development/05-concurrency/workers.ipynb) |

### 02 — Software architecture

| Topic | Existing lessons |
| --- | --- |
| Clean Architecture | [Clean Architecture](02-software-architecture/01-clean-architecture/clean-architecture.md) |

### 03 — Distributed systems

| Topic | Existing lessons |
| --- | --- |
| Caching | [Cache aside](03-distributed-systems/01-caching/cache.ipynb) · [Redis](03-distributed-systems/01-caching/redis.ipynb) · [Invalidation](03-distributed-systems/01-caching/invalidation.ipynb) |
| Messaging | [Queue](03-distributed-systems/02-messaging/queue.ipynb) · [Kafka](03-distributed-systems/02-messaging/kafka.ipynb) · [RabbitMQ](03-distributed-systems/02-messaging/rabbitmq.ipynb) |
| Failure recovery | [Retries](03-distributed-systems/03-failure-recovery/retries.ipynb) · [Idempotency](03-distributed-systems/03-failure-recovery/idempotency.ipynb) |

### 04 — Production engineering

| Topic | Existing lessons |
| --- | --- |
| Twelve-Factor App | [Codebase](04-production-engineering/01-twelve-factor/codebase.ipynb) · [Dependencies](04-production-engineering/01-twelve-factor/dependencies.ipynb) · [Config](04-production-engineering/01-twelve-factor/config.ipynb) · [Build, release, run](04-production-engineering/01-twelve-factor/release.ipynb) · [Processes](04-production-engineering/01-twelve-factor/processes.ipynb) · [Port binding](04-production-engineering/01-twelve-factor/port.ipynb) · [Concurrency](04-production-engineering/01-twelve-factor/concurrency.ipynb) · [Disposability](04-production-engineering/01-twelve-factor/disposability.ipynb) · [Dev/prod parity](04-production-engineering/01-twelve-factor/parity.ipynb) |
| Observability | [Logging](04-production-engineering/02-observability/logging.ipynb) · [Metrics](04-production-engineering/02-observability/metrics.ipynb) · [Health checks](04-production-engineering/02-observability/health.ipynb) |

**Twelve-Factor cross-references:** see the [factor index](04-production-engineering/01-twelve-factor/README.md) for backing services, logs, and admin processes.

## Project implementation

The [REST API project](90-projects/01-rest-api/) combines the lessons. Follow a request through these files:

| Responsibility | Implementation |
| --- | --- |
| Controllers and request/response models | [Routes](90-projects/01-rest-api/app/interface/tasks.py) · [Schemas](90-projects/01-rest-api/app/interface/schemas.py) |
| Business logic | [Services](90-projects/01-rest-api/app/application/services.py) |
| Domain data | [Entities](90-projects/01-rest-api/app/domain/entities.py) |
| Repository interfaces | [Ports](90-projects/01-rest-api/app/application/ports.py) |
| Database adapters and ownership queries | [Repositories](90-projects/01-rest-api/app/infrastructure/repositories.py) |
| Dependency wiring | [Application entry point](90-projects/01-rest-api/app/main.py) |
| Verification | [Tests](90-projects/01-rest-api/tests/) |

**Planned project:** a background-job API for report generation, combining queues, workers, caching, retries, and deployment.

## Planned lessons

These are gaps in dedicated teaching material, not necessarily absent code. Add folders when lessons are ready.

| Area | Coverage to develop |
| --- | --- |
| **Backend** | Data models and service logic; authorization and ownership; pagination/filtering; API versioning; connection pooling; query performance. Services, entities, ownership checks, and pagination already have REST project examples above. |
| **Architecture** | SOLID, design patterns, Hexagonal Architecture, DDD, units of work, monolith vs microservices, requirements and quality attributes, architecture decision records, and schema/API evolution. |
| **Distributed systems** | Event-driven architecture, replication, partitioning, consistency, networking fundamentals, load balancing, circuit breakers, and backpressure. Expand ordering/delivery guarantees beyond the existing Kafka and RabbitMQ examples. |
| **Production** | Docker, CI/CD, Kubernetes, SLOs, alerting, incident response, secrets/TLS, tracing, load testing, backups and restore testing, and rollback. Build on the existing configuration and release notebooks. |

**Priorities:** data models/services → authorization → query performance/pagination → Docker/configuration → networking → restore/rollback. Continue testing throughout.

**Target for architecture, distributed systems, and production: levels 3–4.** Level 3 means independently building and explaining a bounded project; level 4 adds failure handling and tradeoffs supported by tests or measurements.

## Organization and sources

This layout adapts the sources below to a small learning repository. The folder names and numbers are our navigation choices; the books do not prescribe this exact structure.

| Learning area | Source | How it guides placement |
| --- | --- | --- |
| **Backend development** | [Python: asyncio](https://docs.python.org/3.12/library/asyncio.html) and [Architecture Patterns with Python](https://www.cosmicpython.com/book/preface.html) | Keep application implementation, storage access, tests, and local concurrency together. |
| **Software architecture** | [Architecture Patterns with Python: Repository Pattern](https://www.cosmicpython.com/book/chapter_02_repository.html) | Study domain models, service layers, repositories, ports, and dependency direction as design decisions. Link to their backend implementations. |
| **Distributed systems** | [Designing Data-Intensive Applications](https://dataintensive.net/) and [Architecture Patterns with Python](https://www.cosmicpython.com/book/preface.html) | Study data-system tradeoffs and communication across services: caching, messaging, and failure recovery. |
| **Production engineering** | [Google SRE book](https://sre.google/sre-book/table-of-contents/) and [The Twelve-Factor App](https://12factor.net/) | Group configuration, release, deployment, monitoring, and operational reliability. |

**Placement rules:** choose the lesson's main learning outcome, then link from other areas where relevant.

- **Local concurrency vs distributed processing:** async tasks, threads, processes, locks, and local worker pools belong in backend. Brokers, delivery guarantees, and coordination across services belong in distributed systems.
- **Storage implementation vs storage design:** SQL, ORM, and repository exercises belong in backend. Replication, partitioning, and consistency tradeoffs belong in distributed systems when those lessons are added.
- **Patterns vs framework usage:** general dependency inversion and service boundaries belong in architecture. FastAPI dependency injection and route wiring remain backend examples.
- **Application recovery vs operations:** retries and duplicate handling live with failure recovery. Alerting, incident response, and service-level objectives belong in production.

Some distributed-systems notebooks use in-memory examples to introduce a concept. These are teaching models: an in-memory idempotency store, for example, does not coordinate multiple application instances or survive a restart.

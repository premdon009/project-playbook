# Web apps and APIs

For sites, internal tools and services with users and a database. See also [shared layers](shared-layers.md).

### Backend
- **Default:** [Django](https://docs.djangoproject.com/en/stable/), because login, admin, forms and migrations come with it. Choose a long-term support version for calm upgrades.
- **Alternatives:** [FastAPI](https://fastapi.tiangolo.com/) for an API without pages; [Litestar](https://docs.litestar.dev/latest/) for a similar API with more built in.
- **Don't use the default when:** you only serve JSON to other programs, or the team's strength is another language.
- **Licence:** Django BSD-3-Clause; FastAPI MIT; Litestar MIT.
- **Checked:** 2026-12-23

### Database
- **Default:** [PostgreSQL](https://www.postgresql.org/docs/current/), because it does constraints, JSON, search, queues and vectors well enough to delay every other store.
- **Alternatives:** [SQLite](https://www.sqlite.org/whentouse.html) for one server with few writers.
- **Don't use the default when:** nobody can run it and no managed offer fits.
- **Licence:** PostgreSQL PostgreSQL Licence; SQLite public domain.
- **Checked:** 2026-12-23

### Database access and migrations
- **Default:** [SQLAlchemy](https://docs.sqlalchemy.org/en/21/) with [Alembic](https://alembic.sqlalchemy.org/en/latest/), unless you use Django, whose own ORM and migrations are the right choice there.
- **Alternatives:** [psycopg](https://www.psycopg.org/psycopg3/docs/) with plain SQL for small services.
- **Don't use the default when:** you use Django, or have ten queries and like SQL. Read every generated migration before you commit it.
- **Licence:** SQLAlchemy MIT; Alembic MIT; psycopg LGPL-3.0 (fine as an installed library).
- **Checked:** 2026-12-23

### Frontend
- **Default:** server-made pages with [htmx](https://htmx.org/docs/), because forms, lists and internal tools need little JavaScript. Pin the major version: 4.x is out while the npm `latest` tag still points to 2.x.
- **Alternatives:** [Next.js](https://nextjs.org/docs) for React with server rendering; [React Router](https://reactrouter.com/) for React without tying yourself to a host; [SvelteKit](https://svelte.dev/docs/kit/introduction) for less client code.
- **Don't use the default when:** the screen is an editor, a map, or must work offline. Then use a client framework.
- **Licence:** htmx 0BSD; Next.js MIT; React Router MIT; SvelteKit MIT.
- **Checked:** 2026-12-23

### Styling
- **Default:** [Tailwind CSS](https://tailwindcss.com/docs/installation/using-vite), because styles stay with the markup and unused ones aren't shipped.
- **Alternatives:** [Bootstrap](https://getbootstrap.com/) for ready-made parts and no build step.
- **Don't use the default when:** you have a design system already, or plain CSS is enough.
- **Licence:** Tailwind CSS MIT; Bootstrap MIT.
- **Checked:** 2026-12-23

### Login and users
- **Default:** [Keycloak](https://www.keycloak.org/documentation), because it covers single sign-on, second factors and the standard protocols.
- **Alternatives:** [authentik](https://docs.goauthentik.io/) with an easier admin screen; [Ory Kratos](https://github.com/ory/kratos) if you build your own screens.
- **Don't use the default when:** one app has its own users. The framework's login is enough and there is one server less to patch.
- **Licence:** Keycloak Apache-2.0; authentik MIT with a separately licensed enterprise folder; Ory Kratos Apache-2.0.
- **Checked:** 2026-12-23

### Background jobs
- **Default:** a queue inside PostgreSQL, such as [Procrastinate](https://procrastinate.readthedocs.io/en/stable/), because a job and its data are saved in one transaction.
- **Alternatives:** [pg-boss](https://github.com/timgit/pg-boss) for Node.js; [River](https://riverqueue.com/docs) for Go; [Celery](https://docs.celeryq.dev/en/stable/) with a broker for very high volume.
- **Don't use the default when:** you run many thousands of jobs a second.
- **Licence:** Procrastinate MIT; pg-boss MIT; River MPL-2.0; Celery BSD-3-Clause.
- **Checked:** 2026-12-23

### Cache
- **Default:** none at first. Then [Valkey](https://valkey.io/docs/), the open-source fork of Redis.
- **Alternatives:** [Redis](https://redis.io/docs/latest/), with newer built-in data types.
- **Don't use the default when:** a better query or an HTTP cache header solves it.
- **Licence:** Valkey BSD-3-Clause; Redis 8 and later: a choice of RSALv2, SSPLv1 or AGPL-3.0, of which only the last is open source.
- **Checked:** 2026-12-23

### Browser and API tests
- **Default:** [Playwright](https://playwright.dev/docs/intro) with [axe-core](https://github.com/dequelabs/axe-core) for accessibility.
- **Alternatives:** [Selenium](https://www.selenium.dev/documentation/) for unusual browsers; [Schemathesis](https://schemathesis.readthedocs.io/en/stable/) to test an API against its description.
- **Don't use the default when:** a unit test answers the question. Keep browser tests to the main journeys.
- **Licence:** Playwright Apache-2.0; axe-core MPL-2.0; Selenium Apache-2.0; Schemathesis MIT.
- **Checked:** 2026-12-23

### Throwaway services in tests
- **Default:** [Testcontainers](https://testcontainers.com/), because each test run gets a real, empty database.
- **Alternatives:** [Service containers](https://docs.github.com/en/actions/tutorials/use-containerized-services) in CI, with the same image locally.
- **Don't use the default when:** containers aren't allowed on the machine. Use a separate test database and clear it.
- **Licence:** Testcontainers MIT or Apache-2.0, depending on the language version; Service containers are part of the hosted CI.
- **Checked:** 2026-12-23

### Load tests
- **Default:** [k6](https://grafana.com/docs/k6/latest/), because tests are short scripts with pass and fail limits.
- **Alternatives:** [Locust](https://docs.locust.io/en/stable/) if you prefer Python.
- **Don't use the default when:** you haven't yet looked at the slowest queries. Test only systems you are allowed to load.
- **Licence:** k6 AGPL-3.0; Locust MIT.
- **Checked:** 2026-12-23

### Web server and certificates
- **Default:** [Caddy](https://caddyserver.com/docs/), because it gets and renews certificates by itself.
- **Alternatives:** [nginx](https://nginx.org/en/docs/) for fine control; [Traefik](https://doc.traefik.io/traefik/) for containers that come and go.
- **Don't use the default when:** your host already ends TLS for you. On Kubernetes, don't start with the community ingress-nginx controller, which was [retired in March 2026](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/).
- **Licence:** Caddy Apache-2.0; nginx BSD-2-Clause; Traefik MIT.
- **Checked:** 2026-12-23

### Running it
- **Default:** [Docker Compose](https://docs.docker.com/compose/) on one server, because one file describes everything.
- **Alternatives:** [Podman](https://docs.podman.io/en/latest/) without a root service; [K3s](https://docs.k3s.io/) when you really need several machines.
- **Don't use the default when:** one server may not fail, or a managed platform costs less than your time.
- **Licence:** Docker Compose Apache-2.0 (Docker Desktop has its own paid terms for larger companies); Podman Apache-2.0; K3s Apache-2.0.
- **Checked:** 2026-12-23

### Infrastructure as code
- **Default:** [OpenTofu](https://opentofu.org/docs/), because it stays open source, encrypts its state and reads most existing Terraform files.
- **Alternatives:** [Terraform](https://developer.hashicorp.com/terraform/docs) if you use its vendor's hosted service.
- **Don't use the default when:** one server and a short script are all there is.
- **Licence:** OpenTofu MPL-2.0; Terraform 1.6 and later Business Source License 1.1, which forbids competing offers.
- **Checked:** 2026-12-23

### Backups
- **Default:** [pgBackRest](https://pgbackrest.org/) for PostgreSQL and [restic](https://restic.net/) for files. Both can check what they stored.
- **Alternatives:** [pg_dump](https://www.postgresql.org/docs/current/app-pgdump.html) for small databases where losing a day is acceptable.
- **Don't use the default when:** a managed database already restores to a point in time. Test that restore too.
- **Licence:** pgBackRest MIT; restic BSD-2-Clause; pg_dump PostgreSQL Licence.
- **Checked:** 2026-12-23

### Security tests
- **Default:** [ZAP](https://www.zaproxy.org/docs/) against a test copy and [Semgrep](https://docs.semgrep.dev/) on the code.
- **Alternatives:** [CodeQL](https://codeql.github.com/docs/) for deeper analysis of public repos.
- **Don't use the default when:** nobody will read the findings. Start with a few rules and grow.
- **Licence:** ZAP Apache-2.0; Semgrep LGPL-2.1 for the engine, with separate terms for its rules; CodeQL is free for public repos, with proprietary terms otherwise.
- **Checked:** 2026-12-23

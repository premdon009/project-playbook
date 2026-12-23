# Shared layers

Picks that fit almost any project. Each entry gives a default, one or two alternatives, when to choose something else, the licence, and the date it was checked. A default is a starting point, not a rule: a tool your team already knows well often wins.

Licences are those of the tool itself. For anything you host, sell or embed, read the licence text.

### CI
- **Default:** [GitHub Actions](https://docs.github.com/en/actions), because it sits next to the code and needs no server. Pin every action to a commit SHA (DEP-02).
- **Alternatives:** [Forgejo Actions](https://forgejo.org/docs/latest/user/actions/overview/) for self-hosting with nearly the same workflow format.
- **Don't use the default when:** code may not leave your network, or your builds need long runs on special hardware and the minutes get expensive.
- **Licence:** GitHub Actions is a hosted service (its runner is MIT); Forgejo Actions GPL-3.0-or-later.
- **Checked:** 2026-12-23

### Dependency updates
- **Default:** [Renovate](https://docs.renovatebot.com/), because it covers most package managers, pins digests, and has a minimum release age.
- **Alternatives:** [Dependabot](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-version-updates), which is built into GitHub and simpler to start.
- **Don't use the default when:** you have one small repo and Dependabot's settings are enough.
- **Licence:** Renovate AGPL-3.0 (using it as a bot puts no duty on your code); Dependabot MIT.
- **Checked:** 2026-12-23

### Secret scanning
- **Default:** [gitleaks](https://github.com/gitleaks/gitleaks), because it is fast, works offline and scans the whole history. Its maintainer calls it feature complete, with security patches only.
- **Alternatives:** [Betterleaks](https://github.com/betterleaks/betterleaks), the successor by the same author; [TruffleHog](https://github.com/trufflesecurity/trufflehog), which can test whether a found key still works.
- **Don't use the default when:** you need new detection rules regularly. Then plan the move to Betterleaks.
- **Licence:** gitleaks MIT; Betterleaks MIT; TruffleHog AGPL-3.0.
- **Checked:** 2026-12-23

### Vulnerability scanning
- **Default:** [OSV-Scanner](https://google.github.io/osv-scanner/), because it reads lock files directly and uses an open database.
- **Alternatives:** [Grype](https://github.com/anchore/grype) for container images; [Trivy](https://github.com/aquasecurity/trivy) for images, configuration and code in one tool.
- **Don't use the default when:** you mainly ship container images or need to check infrastructure files. If you choose Trivy, pin it by SHA or digest: its releases and actions were [compromised in March 2026](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23) and have since been cleaned.
- **Licence:** OSV-Scanner Apache-2.0; Grype Apache-2.0; Trivy Apache-2.0.
- **Checked:** 2026-12-23

### Software bill of materials
- **Default:** [Syft](https://github.com/anchore/syft), because it handles folders and images and writes both common formats.
- **Alternatives:** [cdxgen](https://github.com/cdxgen/cdxgen) for deeper CycloneDX output from source trees.
- **Don't use the default when:** your build tool already writes a complete one.
- **Licence:** Syft Apache-2.0; cdxgen Apache-2.0.
- **Checked:** 2026-12-23

### Signing releases
- **Default:** [Cosign](https://docs.sigstore.dev/), because it can sign without a long-lived key by using the CI job's identity.
- **Alternatives:** [minisign](https://jedisct1.github.io/minisign/) for plain files and offline checks.
- **Don't use the default when:** users verify without internet, or the public signing log would show something private. Desktop and mobile installers also need the platform's own signature.
- **Licence:** Cosign Apache-2.0; minisign ISC.
- **Checked:** 2026-12-23

### Telemetry standard
- **Default:** [OpenTelemetry](https://opentelemetry.io/docs/), because field names and formats stay the same when you change the backend.
- **Alternatives:** [Prometheus](https://prometheus.io/docs/introduction/overview/) client libraries, if metrics are all you need.
- **Don't use the default when:** it is a small tool that runs on one machine. Structured log lines that follow the same field names are enough.
- **Licence:** OpenTelemetry Apache-2.0; Prometheus Apache-2.0.
- **Checked:** 2026-12-23

### Dashboards, logs and alerts
- **Default:** [Grafana](https://grafana.com/docs/grafana/latest/) with Loki for logs, Tempo for traces and Alloy as the collector.
- **Alternatives:** [VictoriaMetrics](https://docs.victoriametrics.com/) for metrics with little memory; [Sentry](https://docs.sentry.io/) for grouped application errors.
- **Don't use the default when:** one server and one app are all you have. Start with error tracking and an uptime check. For new set-ups avoid Promtail, which [reached end of life](https://grafana.com/docs/loki/latest/send-data/promtail/) on 2026-03-02.
- **Licence:** Grafana, Loki and Tempo AGPL-3.0, Alloy Apache-2.0; VictoriaMetrics Apache-2.0; Sentry FSL-1.1-Apache-2.0, which is source-available and forbids a competing service.
- **Checked:** 2026-12-23

### Docs site
- **Default:** [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/), because plain Markdown gives a searchable site with a strict build.
- **Alternatives:** [Zensical](https://zensical.org/), by the same team and still in beta; [Starlight](https://starlight.astro.build/) for teams that use JavaScript.
- **Don't use the default when:** you start a site that must live for years. Material gets [critical fixes only](https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/), until 2027-05-05, so try Zensical or Starlight first. If a README and a folder of Markdown do the job, you need no site.
- **Licence:** Material for MkDocs MIT; Zensical MIT; Starlight MIT.
- **Checked:** 2026-12-23

### Encrypted settings and secrets
- **Default:** [SOPS](https://getsops.io/) with [age](https://github.com/FiloSottile/age) keys, because encrypted files sit in the repo and need no server.
- **Alternatives:** [OpenBao](https://openbao.org/) when many services need short-lived secrets; [Vault](https://developer.hashicorp.com/vault), the project OpenBao was forked from.
- **Don't use the default when:** you need rotation, expiry and an access log for each secret. Then use a secret server or your cloud's secret store.
- **Licence:** SOPS MPL-2.0; age BSD-3-Clause; OpenBao MPL-2.0; Vault Business Source License 1.1, which is not open source.
- **Checked:** 2026-12-23

### Workflow checks
- **Default:** [actionlint](https://github.com/rhysd/actionlint) for mistakes and [zizmor](https://docs.zizmor.sh/) for security problems. They find different things.
- **Alternatives:** [OpenSSF Scorecard](https://github.com/ossf/scorecard) for a wider look at a public repo.
- **Don't use the default when:** you don't use GitHub Actions.
- **Licence:** actionlint MIT; zizmor MIT; OpenSSF Scorecard Apache-2.0.
- **Checked:** 2026-12-23

### Commit hooks
- **Default:** [prek](https://prek.j178.dev/), because it reads pre-commit's settings and is one fast binary.
- **Alternatives:** [pre-commit](https://pre-commit.com/), the original with the longest record.
- **Don't use the default when:** you depend on a hook that only works in pre-commit. Repeat the checks in CI either way (CI-06).
- **Licence:** prek MIT; pre-commit MIT.
- **Checked:** 2026-12-23

### Task runner and tool versions
- **Default:** [mise](https://mise.jdx.dev/), because one file pins tool versions and holds the tasks.
- **Alternatives:** [just](https://just.systems/man/en/) for commands only; [Task](https://taskfile.dev/) if you want tasks that skip unchanged work.
- **Don't use the default when:** the language's own tool already pins the runtime and runs scripts.
- **Licence:** mise MIT; just CC0-1.0; Task MIT.
- **Checked:** 2026-12-23

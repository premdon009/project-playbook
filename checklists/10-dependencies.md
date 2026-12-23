# Dependencies and supply chain

You ship everything your dependencies ship. See [pin actions and images](../howto/pin-actions-and-images.md).

- [ ] **DEP-01** · must · all · Commit a lock file, and let CI fail when it doesn't match.
  - Why: Builds must not depend on the day they run.
  - Source: [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md)
- [ ] **DEP-02** · must · all · Pin CI actions to a full commit SHA, with the version in a comment.
  - Why: Tags can be moved: in 2025 and 2026 popular actions were repointed to code that stole secrets.
  - Source: [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use), [CISA alert, 2025-03-18](https://www.cisa.gov/news-events/alerts/2025/03/18/supply-chain-compromise-third-party-tj-actionschanged-files-cve-2025-30066-and-reviewdogaction), [Trivy advisory, 2026-03-21](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
- [ ] **DEP-03** · must · web, api · Pin base images by digest and rebuild them on a schedule.
  - Why: A tag changes under you, and a digest never gets patches by itself.
  - Source: [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md)
- [ ] **DEP-04** · must · all · Scan for known vulnerabilities in CI and weekly without a change.
  - Why: Most advisories arrive after you merged.
  - Source: [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md)
- [ ] **DEP-05** · must · all · Set a minimum release age of several days for updates, with a written way round it for security fixes.
  - Why: Most malicious releases are found within days.
  - Source: [Renovate minimum release age](https://docs.renovatebot.com/key-concepts/minimum-release-age/), [uv settings](https://docs.astral.sh/uv/reference/settings/), [pnpm settings](https://pnpm.io/settings/dependency-resolution)
- [ ] **DEP-06** · must · all · Ask three things before adding a dependency: do we need it, who maintains it, what does the licence demand.
  - Why: Removing it later is much harder.
  - Source: [OpenSSF guide to evaluating software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software)
- [ ] **DEP-07** · should · all · Build a software bill of materials for each release.
  - Why: When the next big hole is announced, you can answer "are we affected?".
  - Source: [CycloneDX](https://cyclonedx.org/), [SPDX](https://spdx.dev/)
- [ ] **DEP-08** · should · all · Look for unused and undeclared dependencies.
  - Why: Unused ones add risk, and undeclared ones break without warning.
  - Source: field experience
- [ ] **DEP-09** · should · all · Review each dependency's upkeep once or twice a year: last release, open security issues, owner changes, end-of-life notices.
  - Why: Tools retire quietly.
  - Source: [OpenSSF guide to evaluating software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software)
- [ ] **DEP-10** · should · all · Treat scanners and build tools as dependencies too: pin them and delay their updates.
  - Why: A scanner sees your code and secrets, and scanners have been compromised.
  - Source: [Trivy advisory, 2026-03-21](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)
- [ ] **DEP-11** · should · all · Turn off or allow-list install scripts where the package manager permits it.
  - Why: Worms spread through them.
  - Source: [CISA alert, 2025-09-23](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem)
- [ ] **DEP-12** · should · all · Give CI jobs read-only tokens, and add rights job by job.
  - Why: A bad dependency gets whatever the job has.
  - Source: [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [ ] **DEP-13** · should · all · Use one pinning style throughout a manifest.
  - Why: Mixed exact and loose pins make updates unpredictable.
  - Source: field experience
- [ ] **DEP-14** · later · all · Check signatures or provenance of what you download.
  - Why: It proves where the file was built.
  - Source: [SLSA 1.2](https://slsa.dev/spec/v1.2/), [Sigstore](https://docs.sigstore.dev/)
- [ ] **DEP-15** · later · all · Keep a copy of packages you can't build without.
  - Why: Registries go down and packages get removed.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* A vulnerability job that passes when its database can't be reached.
* An update bot with hundreds of open pull requests.
* Vendored files without a version or hash.

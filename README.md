# Project playbook

What to do, and what to look for, at every level of a software project: from the first idea to the yearly audit. Plus suggested tools for each layer, short how-to guides and templates.

It is meant for one person or a small team, and works for command-line tools, data tools, web apps, APIs, AI features, mobile and desktop apps, and libraries.

## How to use it

- **New project:** follow [Start a new project](howto/start-a-new-project.md).
- **Existing project:** follow [Improve an existing project](howto/improve-an-existing-project.md).
- **Looking for a tool:** open the [stack file](#stacks) for your project type.
- **With an AI assistant:** point it at one checklist and ask for met, gap or not applicable, with evidence for each item.

You aren't meant to do everything. Skip what doesn't fit, and write down why.

## How to read an item

```text
- [ ] **DATA-05** · must · all · Back up data that can't be rebuilt, and restore it on a schedule to prove it works.
  - Why: An untested backup is a hope.
  - Source: NIST SP 800-34
```

| Part | Meaning |
| --- | --- |
| Id | Fixed. It is never reused, so you can cite it in commits and reports |
| *must* | Leaving it out will likely cost data, security or trust |
| *should* | Do it unless you have a reason not to |
| *later* | Worth it once the project grows |
| Project types | `all`, or some of `cli`, `data`, `web`, `api`, `ai`, `mobile`, `desktop`, `library` |
| Source | A public reference, or "field experience" when it comes from practice and not from a standard |

## Checklists

| Level | What it covers |
| --- | --- |
| [Idea and planning](checklists/01-planning.md) | Purpose, scope, decisions, rejected ideas |
| [Architecture](checklists/02-architecture.md) | Layers, ownership of data, outside services |
| [Repo setup](checklists/03-repo-setup.md) | Licence, versions, config, README |
| [Code](checklists/04-code.md) | Types, errors, dead code, duplicates |
| [Data](checklists/05-data.md) | Constraints, migrations, imports, retention |
| [API and backend](checklists/06-api.md) | Access, validation, paging, repeat-safe submits |
| [UI, CLI and accessibility](checklists/07-ui.md) | Keyboard, exit codes, errors, progress |
| [Security and privacy](checklists/08-security.md) | Secrets, login, uploads, personal data |
| [Logs, errors and metrics](checklists/09-logs.md) | What to log, masking, retention, alerts |
| [Dependencies and supply chain](checklists/10-dependencies.md) | Lock files, pins, release age, upkeep |
| [Tests](checklists/11-tests.md) | Real services, unhappy paths, flaky tests |
| [Speed](checklists/12-speed.md) | Baselines, stress runs, rejected trials |
| [CI](checklists/13-ci.md) | One script, lanes, honest results |
| [Release](checklists/14-release.md) | Changelog, signing, upgrade, rollback |
| [Operations](checklists/15-operations.md) | Restore, health, long jobs, incidents |
| [Docs](checklists/16-docs.md) | Readers, working commands, generated pages |
| [AI-assisted work](checklists/17-ai.md) | Instructions, limits, evidence |
| [Audit and upkeep](checklists/18-audit.md) | Findings, scores, quarterly checks |

## Stacks

Each layer has a default, alternatives, when not to use the default, licences and the date it was checked.

- [Shared layers](stacks/shared-layers.md): CI, scanning, signing, telemetry, docs, secrets
- [Python CLI and data tools](stacks/python-cli-and-data.md)
- [Web apps and APIs](stacks/web-apps-and-apis.md)
- [AI and LLM apps](stacks/ai-and-llm-apps.md)
- [Mobile and desktop apps](stacks/mobile-and-desktop.md)

These are one maintainer's picks, not a ranking. Nobody paid for a place, and facts change after the date shown.

## How-to guides

- [Start a new project](howto/start-a-new-project.md)
- [Improve an existing project](howto/improve-an-existing-project.md)
- [Run an audit](howto/run-an-audit.md)
- [OWASP by project type](howto/owasp-by-project-type.md)
- [Safe logging](howto/safe-logging.md)
- [Pin actions and images, and delay updates](howto/pin-actions-and-images.md)
- [Restore drill](howto/restore-drill.md)
- [Publish a private repo safely](howto/publish-a-private-repo.md)

## Templates

Copy a file, replace the parts in `<angle brackets>`, and delete what you don't need.

- [README](templates/readme.md)
- [Decision record](templates/decision-record.md)
- [Changelog](templates/changelog.md)
- [Security policy](templates/security-policy.md)
- [Agent memory file](templates/agent-memory.md)
- [Audit report](templates/audit-report.md)
- [CI workflow](templates/ci-workflow.yml)

## Check it

Python 3.11 or later is enough, with nothing to install:

```bash
python3 scripts/check.py            # format, ids, index, stack entries, inner links
python3 scripts/check.py --links    # also opens every outside link
python3 -m unittest discover -s tests
```

## More

[Ideas not tried yet](TODO.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)

## Licence

Text: [Creative Commons Attribution 4.0](LICENSE). Scripts and templates: [MIT](LICENSE-CODE), so you can use the templates in any project without naming this one.

# Pin actions and images, and delay updates

A tag is a label that its owner, or a thief with the owner's password, can move. A commit SHA or an image digest can't be moved.

## CI actions

```yaml
- uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
```

Find the SHA of a release tag:

```bash
gh api repos/actions/checkout/commits/v7.0.1 --jq .sha
```

Keep the version in the comment, because update bots read it. GitHub can also [refuse workflows with unpinned actions](https://blog.github.com/changelog/2025-08-15-github-actions-policy-now-supports-blocking-and-sha-pinning-actions/), for a repo or a whole organisation.

## Container images

```dockerfile
FROM python:3.15-slim@sha256:<digest>
```

`docker buildx imagetools inspect python:3.15-slim` prints the digest. A pinned image gets no patches by itself, so let a bot raise the digest every week.

## Minimum release age

Most malicious releases are found within days, so wait before you take a new one.

| Tool | Setting | Unit |
| --- | --- | --- |
| [Renovate](https://docs.renovatebot.com/key-concepts/minimum-release-age/) | `minimumReleaseAge` | text, such as `7 days` |
| [uv](https://docs.astral.sh/uv/reference/settings/) | `exclude-newer`, and `exclude-newer-package` for exceptions | date, or text such as `7 days` |
| [pip](https://pip.pypa.io/en/stable/cli/pip_install/) | `--uploaded-prior-to` | date, or `P7D` |
| [npm](https://docs.npmjs.com/cli/v11/using-npm/config) | `min-release-age` | days |
| [pnpm](https://pnpm.io/settings/dependency-resolution) | `minimumReleaseAge`, and `minimumReleaseAgeExclude` for exceptions | minutes |

Mind the units: 7 means a week in one tool and seven minutes in another.

Write down who may skip the wait for an urgent security fix, and how.

## If a tool you use was compromised

1. Find out whether you ran the bad version: search lock files, CI logs and image digests by date.
2. Treat every secret that job could read as leaked. Rotate it.
3. Move to a version named as clean by the maintainer, pinned.
4. Write down what happened (OPS-06).

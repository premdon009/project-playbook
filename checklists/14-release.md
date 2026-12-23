# Release

A release is a promise that you can repeat and take back.

- [ ] **REL-01** · must · all · Keep a changelog with dated versions, written for users.
  - Why: Commit lists don't tell people what changed for them.
  - Source: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
- [ ] **REL-02** · must · all · Give each release a version number with a clear meaning.
  - Why: People need to know whether an upgrade is safe.
  - Source: [Semantic Versioning](https://semver.org/)
- [ ] **REL-03** · must · web, api, desktop, mobile, data · Test the upgrade from the previous version with existing data.
  - Why: Fresh installs work, and upgrades are what users do.
  - Source: field experience
- [ ] **REL-04** · must · web, api, data · Write down the way back, and try it. Note where a migration makes it impossible.
  - Why: You need it on the worst day.
  - Source: field experience
- [ ] **REL-05** · should · all · Build releases in CI from a tag, never on a laptop.
  - Why: You know what went in.
  - Source: [SLSA 1.2](https://slsa.dev/spec/v1.2/)
- [ ] **REL-06** · should · all · Sign what you ship and publish how to verify it.
  - Why: Users can tell your build from somebody else's.
  - Source: [Sigstore](https://docs.sigstore.dev/), [SLSA 1.2](https://slsa.dev/spec/v1.2/)
- [ ] **REL-07** · should · desktop, mobile · Track the expiry of signing certificates and store accounts, with a reminder.
  - Why: Publicly trusted code-signing certificates now last 460 days at most.
  - Source: [CA/Browser Forum ballot CSC-31](https://cabforum.org/2025/11/17/ballot-csc-31-maximum-validity-reduction/)
- [ ] **REL-08** · should · all · Try the released file on a clean machine.
  - Why: It finds the file you forgot to package.
  - Source: field experience
- [ ] **REL-09** · should · web, api, mobile · Release to a small group first, watch the errors, then widen.
  - Why: Fewer people meet the bug.
  - Source: field experience
- [ ] **REL-10** · should · library, api · Announce removals one release ahead, with the replacement.
  - Why: Users can plan.
  - Source: [Semantic Versioning](https://semver.org/)
- [ ] **REL-11** · later · all · Make builds reproducible.
  - Why: Anyone can check that the binary matches the source.
  - Source: [Reproducible Builds](https://reproducible-builds.org/)

## Look for

Signs that something here has gone wrong:

* A changelog that stops three versions ago.
* A version number kept by hand in several files.
* An update path that has never been tried.

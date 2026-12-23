# Repo setup

What a stranger needs to clone, run and trust the repo.

- [ ] **REPO-01** · must · all · State a licence in a file at the top level.
  - Why: Without one, nobody else may legally use the code.
  - Source: [Choose a License](https://choosealicense.com/), [OpenSSF Best Practices](https://www.bestpractices.dev/en/criteria/0)
- [ ] **REPO-02** · must · all · Pin the runtime version in a file that the tools read.
  - Why: "Works on my machine" is usually a version difference.
  - Source: field experience
- [ ] **REPO-03** · must · all · Commit a config template with dummy values, and ignore the real config file.
  - Why: People see which settings exist without seeing yours.
  - Source: [Twelve-factor, config](https://12factor.net/config)
- [ ] **REPO-04** · must · all · Keep secrets, real data, personal paths and machine names out of the repo and its history.
  - Why: History is copied with every clone and is hard to rewrite.
  - Source: [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **REPO-05** · must · all · Give the README the purpose, how to install, how to run, how to test and where to get help.
  - Why: It is the only page most visitors read.
  - Source: [OpenSSF Best Practices](https://www.bestpractices.dev/en/criteria/0)
- [ ] **REPO-06** · should · all · Fix line endings and binary types in `.gitattributes`.
  - Why: It ends whole-file diffs between operating systems.
  - Source: [gitattributes](https://git-scm.com/docs/gitattributes)
- [ ] **REPO-07** · should · all · Use the same script names in every project, such as setup, test, lint and run.
  - Why: Nobody should have to learn each repo's commands again.
  - Source: field experience
- [ ] **REPO-08** · should · all · Follow one commit message format.
  - Why: Changelogs and searches can rely on it.
  - Source: [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/)
- [ ] **REPO-09** · should · all · Mark generated files as generated, and give the generator a mode that fails when they are out of date.
  - Why: Hand edits get lost and stale output misleads.
  - Source: field experience
- [ ] **REPO-10** · should · all · Keep build output, logs and scratch files outside the repo or ignored.
  - Why: One careless "add all" publishes them.
  - Source: field experience
- [ ] **REPO-11** · should · all · Add a security policy that says how to report a problem and when to expect a reply.
  - Why: Finders otherwise post it publicly or give up.
  - Source: [OWASP vulnerability disclosure](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)
- [ ] **REPO-12** · should · library · Add a contributing guide.
  - Why: It answers the questions every first pull request raises.
  - Source: [OpenSSF Best Practices](https://www.bestpractices.dev/en/criteria/0)
- [ ] **REPO-13** · later · all · Offer a dev container or one setup script.
  - Why: A new machine is ready in minutes.
  - Source: field experience
- [ ] **REPO-14** · later · all · If some files are encrypted in the repo, test the pattern on file names it should and shouldn't match.
  - Why: A pattern that is too wide encrypts code, and one that is too narrow leaks.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* A README still holding the framework's boilerplate.
* README commands that don't match the code.
* A badge for a check that no longer runs.

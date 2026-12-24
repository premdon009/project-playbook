# Code

Code that says what it means and fails where the mistake is.

- [ ] **CODE-01** · must · all · Run a formatter and a linter with settings kept in the repo.
  - Why: Style stops being a review topic.
  - Source: field experience
- [ ] **CODE-02** · must · all · Turn on strict type checking for new code, and tighten old code file by file.
  - Why: Types catch the mistakes that tests don't think of.
  - Source: field experience
- [ ] **CODE-03** · must · all · Put a reason beside each lint, type or security exemption.
  - Why: A bare exemption can't be reviewed or removed.
  - Source: field experience
- [ ] **CODE-04** · must · all · Name the text encoding whenever you open a text file.
  - Why: The default differs between systems and breaks on the first accent.
  - Source: [PEP 597](https://peps.python.org/pep-0597/)
- [ ] **CODE-05** · must · all · Catch only the errors you can handle. Let the rest reach one shared handler.
  - Why: A swallowed error becomes wrong data later.
  - Source: [OWASP error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html), [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [ ] **CODE-06** · must · all · Pass values to SQL, shells and templates as parameters, never by joining text.
  - Why: Joined text is how injection happens.
  - Source: [OWASP SQL injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [ ] **CODE-07** · should · all · Limit function complexity with a lint rule.
  - Why: Long branching functions hide bugs and resist tests.
  - Source: field experience
- [ ] **CODE-08** · should · all · Look for dead code on a schedule, and confirm each finding by hand before removing it.
  - Why: Scanners miss names used through reflection, configuration or plugins.
  - Source: field experience
- [ ] **CODE-09** · should · all · Merge duplicate logic, but not code that only looks alike today.
  - Why: One fix must land in one place, while a forced merge couples unrelated rules.
  - Source: field experience
- [ ] **CODE-10** · should · all · Keep times in UTC with a zone attached, and convert only for display.
  - Why: Local times are ambiguous twice a year.
  - Source: [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html)
- [ ] **CODE-11** · should · all · Use exact decimals or whole units for money and counts that must match.
  - Why: Binary fractions don't add up.
  - Source: field experience
- [ ] **CODE-12** · should · all · Before adopting a lint rule, run it on the code and read the findings.
  - Why: A rule that is mostly noise trains people to add exemptions.
  - Source: field experience
- [ ] **CODE-14** · should · all · Find your own settings and schema files from a fixed place, never from the folder the user happens to be in, and stop if one is missing.
  - Why: The program otherwise runs without its rules and still reports success.
  - Source: field experience
- [ ] **CODE-15** · should · all · Let automatic clean-up delete only files whose names your program writes, and skip one that is in use.
  - Why: A loose pattern deletes somebody else's file, and one locked file stops the whole clean-up.
  - Source: field experience
- [ ] **CODE-13** · later · all · Make unusual states impossible to express: enums and small types instead of loose text.
  - Why: The compiler or type checker then does the checking.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* "Except and pass".
* Comments that repeat the code, and none that say why.
* Copied error messages that name the wrong thing.

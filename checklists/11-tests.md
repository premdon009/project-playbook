# Tests

A test that can't fail is documentation at best.

- [ ] **TEST-01** · must · all · Ship a test with every change. For a bug, first write the test that fails.
  - Why: It proves the fix and keeps it fixed.
  - Source: field experience
- [ ] **TEST-02** · must · data, web, api · Test against the real database engine, created and thrown away for the test.
  - Why: Stand-ins accept what the real one refuses.
  - Source: [Testcontainers](https://testcontainers.com/)
- [ ] **TEST-03** · must · all · Fail when a needed service is missing in CI. Don't skip silently.
  - Why: A green run with 200 skipped tests is not green.
  - Source: field experience
- [ ] **TEST-04** · must · all · Test the unhappy paths: missing file, bad row, no network, full disk, cancelled run.
  - Why: That is where data gets lost.
  - Source: [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [ ] **TEST-05** · must · all · Test that planted secrets and personal data don't reach logs, exports or errors.
  - Why: Masking breaks quietly.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **TEST-06** · should · all · Fix or remove a flaky test within days, and never settle for re-running it.
  - Why: People stop believing red.
  - Source: [Google testing blog on flaky tests](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html), [pytest on flaky tests](https://docs.pytest.org/en/stable/explanation/flaky.html)
- [ ] **TEST-07** · should · all · Make tests independent of order, time zone, clock, locale and each other.
  - Why: Hidden links appear when you run them in parallel.
  - Source: [pytest on flaky tests](https://docs.pytest.org/en/stable/explanation/flaky.html)
- [ ] **TEST-08** · should · all · Make warnings fail the tests, with a short list of exceptions.
  - Why: Today's warning is the next upgrade's error.
  - Source: [pytest warnings](https://docs.pytest.org/en/stable/how-to/capture-warnings.html)
- [ ] **TEST-09** · should · all · Use property-based tests for parsers, encoders and calculations.
  - Why: They try the input you wouldn't.
  - Source: [Hypothesis](https://hypothesis.readthedocs.io/en/latest/)
- [ ] **TEST-10** · should · all · Use golden files for reports and screens, and read the diff before accepting a new one.
  - Why: Blind updates turn them into decoration.
  - Source: field experience
- [ ] **TEST-11** · should · web · Test user journeys through visible roles and text, not CSS paths.
  - Why: Such tests survive redesigns.
  - Source: [Playwright best practices](https://playwright.dev/docs/best-practices)
- [ ] **TEST-12** · should · web, api · Test permissions as a table: each role against each route.
  - Why: Gaps show as empty cells.
  - Source: [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **TEST-13** · should · all · Generate fixtures from a script with a fixed seed.
  - Why: Anyone can rebuild or extend them.
  - Source: field experience
- [ ] **TEST-15** · should · cli, api · Test that each option changes the result, not only that it is accepted.
  - Why: An option can be read, documented and then ignored without any error.
  - Source: field experience
- [ ] **TEST-14** · later · all · Break the code on purpose now and then to see whether a test fails.
  - Why: Coverage shows what ran, not what was checked.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* Test files that the runner never collects.
* Tests that read the developer's own files or running tools.
* Asserts inside a loop that never runs.

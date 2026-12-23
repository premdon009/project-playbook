# API and backend

Assume every caller is confused, impatient or hostile, sometimes all three.

- [ ] **API-01** · must · web, api · Deny by default. Each route states who may call it, and a test fails for a route that doesn't.
  - Why: The forgotten route is the one that leaks.
  - Source: [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [ ] **API-02** · must · web, api · Check on the server that the caller may touch this exact record, not only this kind of record.
  - Why: Changing an id in the address is the oldest attack there is.
  - Source: [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
- [ ] **API-03** · must · web, api · Validate input at the edge against a schema: type, length, range and allowed values.
  - Why: Later code can then trust what it gets.
  - Source: [OWASP input validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
- [ ] **API-04** · must · web, api · Put a page size with an upper limit on every list.
  - Why: The table will grow, and one call will then take the service down.
  - Source: [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
- [ ] **API-05** · must · web, api · Make submits safe to repeat, with an idempotency key or a unique constraint.
  - Why: Networks retry and people double-click.
  - Source: [Idempotent requests](https://docs.stripe.com/api/idempotent_requests)
- [ ] **API-06** · must · web, api · Limit request rate, body size and running time.
  - Why: One client shouldn't be able to use everything.
  - Source: [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
- [ ] **API-07** · should · web, api · Return errors in one shape, with a reference number and no internals.
  - Why: Support can find the log line, and attackers learn nothing.
  - Source: [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html), [OWASP error handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html)
- [ ] **API-08** · should · api · Publish a machine-readable description of the API and test the service against it.
  - Why: Hand-written API docs drift.
  - Source: [OWASP REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- [ ] **API-09** · should · all · Test each parser of outside data on recorded samples with private details replaced.
  - Why: You learn that a format changed from a test, not from a user.
  - Source: field experience
- [ ] **API-10** · should · web, api · Limit where the server may connect when an address comes from a user.
  - Why: It can otherwise be made to call your internal systems.
  - Source: [OWASP SSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [ ] **API-11** · should · web, api · Move slow work to a job queue, and make each job safe to run twice.
  - Why: Queues deliver again after a crash.
  - Source: field experience
- [ ] **API-12** · should · web, api · Page by key instead of by offset on large or changing lists.
  - Why: Offsets get slower and skip rows when data changes.
  - Source: [Use The Index, Luke](https://use-the-index-luke.com/no-offset)
- [ ] **API-13** · later · api · Say how versions change and how long an old one lives, before the first outside user.
  - Why: Afterwards every change is a negotiation.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* Routes that return more fields than the screen shows.
* A health check that is green while the database is down.
* Admin routes protected only by not being linked.

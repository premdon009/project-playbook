# Logs, errors and metrics

A log is read by someone in trouble. Write for that person, and assume a stranger reads it too. See [safe logging](../howto/safe-logging.md).

- [ ] **LOG-01** · must · all · Decide which events are logged: logins, refusals, exports, setting changes, start, finish and failure of each job.
  - Why: You can't add them after the incident.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [ ] **LOG-02** · must · all · Never log passwords, tokens, session ids, keys or full personal data.
  - Why: Logs are copied to more places than the database.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **LOG-03** · must · all · Mask at the output as well, for messages, extra fields and tracebacks. Test it with planted values.
  - Why: One forgotten call is enough.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **LOG-04** · must · all · Escape line breaks and control characters from outside data.
  - Why: A crafted value can otherwise forge a line or change the terminal.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **LOG-05** · must · all · Write structured lines with UTC time, level, event name, and a run or request id.
  - Why: Searching free text doesn't scale.
  - Source: [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/), [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html)
- [ ] **LOG-06** · must · all · Keep one meaning per level: error means work was lost or a person must act.
  - Why: If errors are normal, nobody reads them.
  - Source: field experience
- [ ] **LOG-07** · should · all · Name in each failure line the thing, the reason, and what happens next.
  - Why: The reader needs all three to decide.
  - Source: field experience
- [ ] **LOG-08** · should · all · Put the step name in its own field, not in the message.
  - Why: Messages stay readable and steps can be counted.
  - Source: [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/)
- [ ] **LOG-09** · should · all · Use the standard field names for errors: type, message and stack trace.
  - Why: Tools then group them without set-up.
  - Source: [OpenTelemetry exceptions in logs](https://opentelemetry.io/docs/specs/semconv/exceptions/exceptions-logs/)
- [ ] **LOG-10** · should · all · Use a standard vocabulary for security events.
  - Why: The same search works in every service.
  - Source: [OWASP logging vocabulary](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html)
- [ ] **LOG-11** · should · all · Log each error once, where it is handled.
  - Why: Five copies of one failure look like five failures.
  - Source: field experience
- [ ] **LOG-12** · should · all · Summarise repeated identical errors with a count.
  - Why: A flood hides the first cause and fills the disk.
  - Source: [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [ ] **LOG-13** · should · all · Decide who may read logs, how long they are kept, and what deletes them.
  - Why: Size limits alone are not a retention rule.
  - Source: [NIST SP 800-92](https://csrc.nist.gov/pubs/sp/800/92/final)
- [ ] **LOG-14** · should · all · Protect the audit trail from edits: append only, separate storage, or hash-chained lines.
  - Why: An intruder edits the log first.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [ ] **LOG-15** · should · all · Make a failed log or audit write visible without stopping the user's work, unless the law says otherwise.
  - Why: A silent gap is found when it's needed.
  - Source: field experience
- [ ] **LOG-16** · should · web, api · Measure traffic, errors, response time and load, and alert on what users feel.
  - Why: Alerts on causes are noisy and still miss outages.
  - Source: [Google SRE book, monitoring](https://sre.google/sre-book/monitoring-distributed-systems/), [Google SRE workbook, alerting](https://sre.google/workbook/alerting-on-slos/)
- [ ] **LOG-17** · should · web, api · Test an alert end to end before you rely on it.
  - Why: An alert sent to an old address is no alert.
  - Source: [OWASP Top 10:2025](https://top10.owasp.org/2025/)
- [ ] **LOG-18** · should · cli, data · Record every run: version, inputs by id, steps, durations, row counts and result.
  - Why: "It was faster last month" becomes a query.
  - Source: field experience
- [ ] **LOG-19** · later · web, api · Trace a request across services with a shared id.
  - Why: It shows which hop is slow.
  - Source: [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/specs/semconv/)

## Look for

Signs that something here has gone wrong:

* Counters written by hand that drift from the real number.
* Debug logging left on in production.
* Personal data in file names, addresses and metric labels.

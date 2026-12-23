# Safe logging

## What to log

- Login, failed login, logout, expired session.
- Refused access, changes to rights and settings.
- Exports, imports, deletions, and any view of unmasked personal data.
- Start, finish, result and duration of each job.
- Errors that lost work or need a person.

## What never to log

- Passwords, tokens, session ids, cookies, API keys, connection strings.
- Full card numbers, identity numbers, phone numbers, health data.
- Whole request bodies and whole database rows.
- Anything the person has not agreed to have collected.

Need to follow one person through the log? Use a keyed hash (HMAC) of the id, with the key stored apart from the log. A plain hash of a phone number can be reversed by trying all numbers.

## One good line

```json
{"time": "2026-01-31T09:15:02.114Z", "level": "ERROR", "event": "import.failed",
 "run_id": "7f3c", "step": "load", "file_id": "a19e", "exception.type": "ValueError",
 "message": "The import stopped: column 'amount' is missing. Nothing was saved. Fix the file and run it again."}
```

It names the thing, the reason and what happens next, and each fact you may want to count has its own field.

## Steps

1. Send all output through one set-up function. No module makes its own handler.
2. Add a filter that masks known patterns in the message, the extra fields and the traceback (LOG-03).
3. Escape line breaks and control characters in values from outside. A JSON formatter does this, and plain text needs it done by hand (LOG-04).
4. Create log files readable by the owner only (SEC-13).
5. Set how long they are kept, and delete only files that your program made (LOG-13).
6. Write a test that logs a fake token, a fake phone number and a value with a line break, then reads every output back (TEST-05).
7. Decide which three events should reach a person at once, and try the alert (LOG-17).

Sources: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [OWASP logging vocabulary](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html), [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/).

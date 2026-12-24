# Data

Data outlives the code that wrote it.

- [ ] **DATA-01** · must · data, web, api, mobile · Put the rules in the database itself: keys, not-null, unique and check constraints.
  - Why: Every writer obeys them, including the script you run by hand.
  - Source: [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)
- [ ] **DATA-02** · must · data, web, api, mobile, desktop · Stamp a schema version, and check it each time the program connects.
  - Why: Old code on a new schema should stop, not guess.
  - Source: field experience
- [ ] **DATA-03** · must · data, web, api, mobile, desktop · Change the schema through numbered migrations that are tested on a copy with realistic data.
  - Why: A migration that works on an empty database proves little.
  - Source: field experience
- [ ] **DATA-04** · must · data, desktop, cli · Allow one writer at a time to an embedded database file.
  - Why: Two writers mean lock errors at best.
  - Source: [DuckDB concurrency](https://duckdb.org/docs/current/connect/concurrency), [When to use SQLite](https://www.sqlite.org/whentouse.html)
- [ ] **DATA-05** · must · all · Back up data that can't be rebuilt, and restore it on a schedule to prove it works.
  - Why: An untested backup is a hope.
  - Source: [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
- [ ] **DATA-16** · must · data, desktop, cli, web · Move, copy, restore or replace a database file together with its side files, such as a write-ahead log, or close it cleanly first.
  - Why: After a crash the newest rows are only in the side file, and an old side file can damage a restored database.
  - Source: [How to corrupt an SQLite database](https://www.sqlite.org/howtocorrupt.html)
- [ ] **DATA-06** · must · data, web, api · Correct released records with an amendment. Never edit them in place.
  - Why: People already acted on the earlier version.
  - Source: field experience
- [ ] **DATA-07** · should · data · Make imports repeatable: record a hash of each input and skip or replace it as a whole.
  - Why: A re-run then can't double the rows.
  - Source: field experience
- [ ] **DATA-08** · should · data · Load columns by name, report unknown ones, and stop when a required one is missing.
  - Why: Senders reorder and rename columns without telling you.
  - Source: field experience
- [ ] **DATA-09** · should · data · Keep the raw input unchanged and derive everything else from it.
  - Why: You can rebuild after finding a bug.
  - Source: field experience
- [ ] **DATA-10** · should · data · Make results repeatable: explicit order, explicit tie-breaks, no "any value" picks.
  - Why: Two runs that differ destroy trust in both.
  - Source: field experience
- [ ] **DATA-11** · should · data · Check that totals agree between summary and detail, in a test.
  - Why: Readers will add them up, so do it first.
  - Source: field experience
- [ ] **DATA-12** · should · web, api · Use optimistic locking (a version column) where two people may edit one record.
  - Why: The later save would silently erase the earlier one.
  - Source: field experience
- [ ] **DATA-13** · should · web, api, data · Where numbers must have no gaps, take them from a locked counter in the same transaction.
  - Why: Database sequences skip numbers after a rollback.
  - Source: field experience
- [ ] **DATA-14** · should · all · Decide how long each kind of data is kept, and delete it automatically after that.
  - Why: Old data is all risk and no value.
  - Source: [OWASP user privacy](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html)
- [ ] **DATA-17** · should · data · When you reload data, load and check the new copy before you drop the old one.
  - Why: A failed file otherwise leaves you with neither.
  - Source: field experience
- [ ] **DATA-15** · later · web, api, data · Chain audit rows by hash and ship a command that verifies the chain.
  - Why: Edits to the trail become visible.
  - Source: [OWASP logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

## Look for

Signs that something here has gone wrong:

* A backup in the same place as the data.
* A view or export used as the input of a migration.
* Tables with no owner.

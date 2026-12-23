# Operations

Plan for the day it breaks while it still works.

- [ ] **OPS-01** · must · web, api, data · Restore a backup into an empty system on a schedule, and write down how long it took.
  - Why: Only a restore proves a backup. See [restore drill](../howto/restore-drill.md).
  - Source: [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
- [ ] **OPS-02** · must · web, api, data · Agree how much data you may lose and how long you may be down.
  - Why: These two numbers decide the backup design and the cost.
  - Source: [NIST SP 800-34](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
- [ ] **OPS-03** · must · web, api · Have a health check that includes the database and other things the app can't work without.
  - Why: "The process is running" isn't health.
  - Source: field experience
- [ ] **OPS-04** · must · cli, data · Make long jobs resumable from the last finished step.
  - Why: A failure at hour five shouldn't cost five hours.
  - Source: field experience
- [ ] **OPS-05** · should · web, api · Keep short run-books for the likely incidents: disk full, certificate expired, database down, leaked secret.
  - Why: Nobody thinks clearly at three in the morning.
  - Source: field experience
- [ ] **OPS-06** · should · web, api · After an incident, write what happened and what changes, without blame.
  - Why: People tell the truth only when it's safe.
  - Source: [Google SRE book, postmortems](https://sre.google/sre-book/postmortem-culture/)
- [ ] **OPS-07** · should · all · Watch the things that expire: certificates, domains, tokens, trials, runtime versions.
  - Why: They fail on a known date and still surprise people.
  - Source: field experience
- [ ] **OPS-08** · should · cli, data, desktop · Test it without internet, if it is meant to work offline.
  - Why: Hidden calls appear only then.
  - Source: field experience
- [ ] **OPS-09** · should · cli, data, desktop · Check free disk space before a big job, and clean up temporary files after a crash.
  - Why: A full disk damages more than the job.
  - Source: field experience
- [ ] **OPS-10** · should · web, api · Describe infrastructure in code and review it like code.
  - Why: You can rebuild it, and see who changed what.
  - Source: field experience
- [ ] **OPS-11** · should · cli, data, desktop · Ship a self-check command that finds leftovers and explains the fix.
  - Why: It answers most support questions.
  - Source: field experience
- [ ] **OPS-12** · later · web, api · Test what happens when each outside service is slow or down.
  - Why: Slow is worse than down.
  - Source: [Google SRE book, monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)

## Look for

Signs that something here has gone wrong:

* Backups that finish in one second.
* One person who has the only key.
* A scheduled job that failed for weeks without anyone hearing.

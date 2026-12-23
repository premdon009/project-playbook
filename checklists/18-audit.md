# Audit and upkeep

Look at the whole thing on purpose, before something makes you. See [run an audit](../howto/run-an-audit.md).

- [ ] **AUD-01** · must · all · Fix the scope and the commit before you start.
  - Why: Findings must point at code that holds still.
  - Source: field experience
- [ ] **AUD-02** · must · all · Give each finding a place, evidence, effect, size and advice.
  - Why: Without evidence it is an opinion.
  - Source: field experience
- [ ] **AUD-03** · must · all · Confirm each scanner finding by hand before you act on it.
  - Why: Scanners don't know your context.
  - Source: field experience
- [ ] **AUD-04** · must · all · Report first, change later. Let the owner choose what is done.
  - Why: Mixing both hides changes and stretches the audit.
  - Source: field experience
- [ ] **AUD-05** · must · all · Report anything that loses data or leaks secrets at once.
  - Why: It can't wait for the report.
  - Source: field experience
- [ ] **AUD-06** · should · all · Score each area as met, gap or not applicable, with a reason.
  - Why: The next audit can be compared with this one.
  - Source: [OpenSSF Best Practices](https://www.bestpractices.dev/en/criteria/0)
- [ ] **AUD-07** · should · all · List what you checked and found fine.
  - Why: Nobody repeats the work, and gaps in coverage show.
  - Source: field experience
- [ ] **AUD-08** · should · all · Compare the result with the plan at the end of every larger piece of work.
  - Why: Dropped items are found while people still remember.
  - Source: field experience
- [ ] **AUD-09** · should · all · Each quarter, re-check: pinned versions, end-of-life dates, exemptions, access rights, restore drill, open to-dos.
  - Why: These decay without anyone touching them.
  - Source: field experience
- [ ] **AUD-10** · should · all · Rank old code by size, change rate, bug history and coverage before rebuilding any of it.
  - Why: Large and ugly but stable code is often best left alone.
  - Source: field experience
- [ ] **AUD-11** · later · all · Run the OpenSSF Scorecard on public repos.
  - Why: It is a free second opinion.
  - Source: [OpenSSF Scorecard checks](https://github.com/ossf/scorecard/blob/main/docs/checks.md)

## Look for

Signs that something here has gone wrong:

* An audit that finds only style problems.
* Findings with no owner and no date.
* The same finding in three audits in a row.

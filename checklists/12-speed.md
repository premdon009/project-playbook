# Speed

Measure, change one thing, measure again.

- [ ] **PERF-01** · must · all · Measure before optimising, and find where the time really goes.
  - Why: Guesses are usually wrong.
  - Source: field experience
- [ ] **PERF-02** · must · all · Write down the target: which action, how much data, how fast.
  - Why: Without it you never finish, or you stop too soon.
  - Source: field experience
- [ ] **PERF-03** · should · all · Keep a fixed baseline: the same data, machine state and version, with the numbers saved.
  - Why: A gain against a moving target is no gain.
  - Source: field experience
- [ ] **PERF-04** · should · all · Run each measurement several times and report the spread.
  - Why: One run can't tell a gain from noise.
  - Source: field experience
- [ ] **PERF-05** · should · data, web, api · Add a stress run with several times the expected data.
  - Why: Some designs fail suddenly, not slowly.
  - Source: field experience
- [ ] **PERF-06** · should · all · Keep a list of trials that didn't help, with numbers.
  - Why: They look like good ideas again next year.
  - Source: field experience
- [ ] **PERF-07** · should · web, api, data · Read the query plan of the slowest queries.
  - Why: One index often beats a week of tuning, and unused indexes only slow writes.
  - Source: field experience
- [ ] **PERF-08** · should · web, api · Look for one query per row on every list page.
  - Why: It is invisible with ten test rows.
  - Source: field experience
- [ ] **PERF-09** · should · all · Check that the faster version gives the same result.
  - Why: Fast and wrong is a common trade.
  - Source: field experience
- [ ] **PERF-10** · should · cli · Limit start-up time in a test.
  - Why: One heavy import makes every command slow.
  - Source: field experience
- [ ] **PERF-13** · should · data, web, api · Write rows in bulk, not one statement per row.
  - Why: The cost per statement is small in a test and rules the run with real data.
  - Source: field experience
- [ ] **PERF-14** · should · all · When a benchmark says "slower", run the old and the new code in turns on the same machine before you look for the cause.
  - Why: The saved baseline comes from another day, and the machine may be what changed.
  - Source: field experience
- [ ] **PERF-11** · later · all · Record timings of real runs, by step.
  - Why: Slow drift shows before anybody complains.
  - Source: field experience
- [ ] **PERF-12** · later · web · Set a size budget for pages and scripts.
  - Why: Weight is added a little at a time.
  - Source: [Web Vitals](https://web.dev/articles/vitals)

## Look for

Signs that something here has gone wrong:

* Caches with no limit and no rule for expiry.
* Benchmarks run on battery power or during a backup.
* Speed claims without a number.

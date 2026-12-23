# Run an audit

An audit is a look at the whole project that ends in a report. Nothing is changed while it runs.

1. **Fix the scope.** Write down the commit, the areas to look at, and what is left out.
2. **Choose the list.** Take the *must* and *should* items that fit the project type.
3. **Collect evidence.** Run the scanners first: secrets, vulnerabilities, unused dependencies, dead code, complexity. Then read the code they point at. A scanner's word alone is not a finding.
4. **Judge each item:** met, gap, not applicable or couldn't check. Each needs one line of evidence, such as a file and line, or a command and its output.
5. **Write each gap** as a numbered finding: place, evidence, effect, risk of changing it, size (small, medium, large) and advice (fix, remove, merge, rebuild, keep).
6. **List what was fine**, so that the next audit can skip it.
7. **Test the report.** Take ten findings at random and repeat them from the text alone. If you can't, the evidence is too thin.
8. **Hand it over.** The owner chooses what is done and in which order. A good default order is: data loss and security, bugs, log gaps, dead code, duplicates, speed, rebuilds.

If you find lost data, a leaked secret or an open door, report it at once and don't wait for step 8.

Use the [audit report template](../templates/audit-report.md).

## Each quarter

A short round between audits:

- Are pinned versions still supported? Check end-of-life dates for the runtime, database and base images.
- Do any scanner or lint exemptions no longer have a reason?
- Does everyone with access still need it?
- Did a restore succeed in the last three months, and how long did it take?
- Which entries in your stack files were checked more than six months ago?
- Which open to-dos will never be done? Close them.

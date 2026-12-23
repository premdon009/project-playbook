# Idea and planning

Decide what you are building, for whom, and what you will leave out, before the first line of code.

- [ ] **PLAN-01** · must · all · Write one paragraph: who it is for, what problem it solves, and how you will know it worked.
  - Why: Without it every later choice is a matter of taste.
  - Source: field experience
- [ ] **PLAN-02** · must · all · List what is out of scope.
  - Why: Most overruns come from work nobody decided to add.
  - Source: field experience
- [ ] **PLAN-03** · must · all · Plan before you build, in proportion to the size: a few lines for a fix, a page for a feature.
  - Why: A wrong plan costs minutes to change, wrong code costs days.
  - Source: field experience
- [ ] **PLAN-04** · must · all · Record each decision that is hard to undo as a short decision record: context, choice, consequences.
  - Why: Six months later nobody remembers why, and the same debate starts again.
  - Source: [ADR](https://adr.github.io/)
- [ ] **PLAN-05** · should · all · Give each piece of work a permanent id and use it in the plan, branch, commits and changelog.
  - Why: One search then shows the whole story. An id is never reused.
  - Source: field experience
- [ ] **PLAN-06** · should · all · Split work into units that can each be merged, tested and undone alone.
  - Why: Small units are reviewed properly and are easy to roll back.
  - Source: [Trunk-based development](https://trunkbaseddevelopment.com/)
- [ ] **PLAN-07** · should · all · Write down how each unit will be verified before starting it.
  - Why: "Done" gets a meaning that isn't decided afterwards.
  - Source: field experience
- [ ] **PLAN-08** · should · all · Keep a list of rejected ideas, each with its reason and what would reopen it.
  - Why: It stops the same trial from being run twice.
  - Source: field experience
- [ ] **PLAN-09** · should · web, api, mobile, data · List the personal and sensitive data you will handle, and why you need each field.
  - Why: Data you never collect can't leak.
  - Source: [OWASP user privacy](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html)
- [ ] **PLAN-10** · should · all · Sketch who might attack or misuse it, what they want, and what stops them.
  - Why: Design flaws are the expensive ones to fix late.
  - Source: [OWASP threat modelling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), [NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)
- [ ] **PLAN-11** · should · all · Check that the licence, terms and rate limits of each outside service allow your use.
  - Why: Finding out after launch can end the project.
  - Source: field experience
- [ ] **PLAN-12** · later · all · Show a sample of the output (screen, report, message) in the plan.
  - Why: People react to a sample far better than to a description of one.
  - Source: field experience
- [ ] **PLAN-13** · later · all · Write the condition under which you would stop or retire the project.
  - Why: Unused software still needs patches.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* A plan with no "out of scope" section.
* Decisions that exist only in chat.
* A target design written as if it were already built.

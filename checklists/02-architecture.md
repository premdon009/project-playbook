# Architecture

Boundaries that hold because a tool checks them, not because people remember them.

- [ ] **ARCH-01** · must · all · Draw the main parts and the direction in which they may depend on each other, on one page.
  - Why: New people and tools need the map before the details.
  - Source: [C4 model](https://c4model.com/)
- [ ] **ARCH-02** · must · all · Enforce the layer rules with a check that fails the build.
  - Why: An unenforced rule is broken within weeks.
  - Source: field experience
- [ ] **ARCH-03** · must · all · Give each kind of data one way in: one module that reads it, validates it and names its errors.
  - Why: Two parsers for one format will disagree.
  - Source: field experience
- [ ] **ARCH-04** · must · all · Let one component own each data store. Others go through its interface, never its files or tables.
  - Why: Shared tables make every schema change a cross-team change.
  - Source: field experience
- [ ] **ARCH-05** · should · all · Keep the core logic free of network, clock, screen and file access. Pass those in.
  - Why: Pure logic is fast to test and easy to move.
  - Source: field experience
- [ ] **ARCH-06** · should · all · Start with one deployable. Split only for a measured reason.
  - Why: Each service adds a network, a deployment and a failure mode.
  - Source: field experience
- [ ] **ARCH-07** · should · all · Put shared code in a package only after a second real user exists.
  - Why: Early sharing freezes the wrong interface.
  - Source: field experience
- [ ] **ARCH-08** · should · all · Set a timeout, a retry limit and a fallback for each outside call.
  - Why: Without them, their outage is your outage.
  - Source: field experience
- [ ] **ARCH-09** · should · all · Keep a register of outside dependencies: service, owner, what breaks without it, how to replace it.
  - Why: It is the first thing you need in an incident.
  - Source: field experience
- [ ] **ARCH-10** · should · web, api · Keep settings that differ between environments outside the code.
  - Why: The same build can then be tested and shipped.
  - Source: [Twelve-factor, config](https://12factor.net/config)
- [ ] **ARCH-11** · should · all · Change a shared interface in three steps: add the new, move the callers, remove the old.
  - Why: Nothing has to change at the same moment.
  - Source: [Parallel change](https://martinfowler.com/bliki/ParallelChange.html)
- [ ] **ARCH-12** · later · all · Mark compatibility code with the condition for removing it.
  - Why: Otherwise it stays forever because nobody dares.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* Import cycles.
* A "utils" module that everything uses and that uses everything.
* Two places that calculate the same number.

# Start a new project

About a day of set-up that saves weeks later. The ids point into the [checklists](../README.md#checklists).

1. Write one page: purpose, users, what is out of scope, how you will know it worked (PLAN-01, PLAN-02).
2. Pick the project type and read its file in [stacks](../README.md#stacks). Record each choice that is hard to undo with the [decision record](../templates/decision-record.md) (PLAN-04).
3. Create the repo with a licence, `.gitignore`, `.gitattributes`, a pinned runtime version and a config template (REPO-01 to REPO-04, REPO-06).
4. Copy the [README](../templates/readme.md), [changelog](../templates/changelog.md), [security policy](../templates/security-policy.md) and [agent memory file](../templates/agent-memory.md), and fill them in.
5. Write one check script that formats, lints, checks types and runs the tests. Run it locally, and call the same script from the [CI workflow](../templates/ci-workflow.yml) (CI-01).
6. Protect the main branch (CI-03).
7. Build the thinnest version that works from end to end, with one real test. Then widen it.
8. Copy every *must* item that fits your project type into your own `CHECKLIST.md`. Tick, or write "not applicable" with a reason.

Leave the *should* items for the second week and the *later* items until something hurts.

# Improve an existing project

Don't try to meet the whole list at once. Work in this order, because each step makes the next one safer.

1. **Stop the losses.** Look for leaked secrets, missing backups, and anything that can lose data (SEC-02, DATA-05). Fix these before all else.
2. **Make it repeatable.** One command to set up, one to test, a lock file, and CI that runs the same script (REPO-07, DEP-01, CI-01).
3. **Pin today's behaviour.** Add tests around the parts you are about to change, even if the behaviour looks odd (TEST-01, TEST-10).
4. **Take stock.** Go through the *must* items and write met, gap or not applicable, each with a reason. Use the [audit guide](run-an-audit.md).
5. **Pick a few.** Let the owner choose what matters. Give each pick its own small change.
6. **Keep the ground you win.** Turn each fixed item into a check that fails when it comes back (AI-07, ARCH-02).

Leave ugly but stable code alone until you have a reason to touch it (AUD-10).

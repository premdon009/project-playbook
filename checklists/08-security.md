# Security and privacy

Use OWASP Top 10:2025 for orientation and ASVS 5.0 for the details. See [OWASP by project type](../howto/owasp-by-project-type.md).

- [ ] **SEC-01** · must · all · Keep secrets in the environment or a secret store, never in code, arguments, logs or images.
  - Why: Arguments show up in process lists, and images are shared.
  - Source: [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **SEC-02** · must · all · Scan for secrets before a commit and again in CI, and scan the whole history once.
  - Why: A deleted secret is still in the history.
  - Source: [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **SEC-03** · must · all · Rotate a leaked secret first, then clean up.
  - Why: The copy is already out.
  - Source: [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [ ] **SEC-04** · must · web, api · Use a proven identity library or service. Don't write your own login.
  - Why: Resets, lockouts and second factors are where home-made logins fail.
  - Source: [OWASP ASVS 5.0](https://asvs.owasp.org/)
- [ ] **SEC-05** · must · web, api · Hash passwords with a slow, salted algorithm made for passwords.
  - Why: A fast hash falls to guessing.
  - Source: [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [ ] **SEC-06** · must · web, api · Give sessions an idle and an absolute limit, and end them on the server at logout.
  - Why: A stolen session should be worth little.
  - Source: [OWASP session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [ ] **SEC-07** · must · cli, data · Stop the run when a login or token expires. Don't continue with partial data.
  - Why: Half a result looks like a whole one.
  - Source: field experience
- [ ] **SEC-08** · must · web, api · Check an upload by its content, limit its size, rename it, and store it outside the web root.
  - Why: The name and type sent by the browser are only claims.
  - Source: [OWASP file upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [ ] **SEC-09** · must · all · Encrypt traffic, and check certificates. Never ship with checking switched off.
  - Why: "Temporary" switches reach production.
  - Source: [OWASP ASVS 5.0](https://asvs.owasp.org/)
- [ ] **SEC-10** · must · data, web, api · Use synthetic or masked data for development, tests, demos and screenshots.
  - Why: Test copies are guarded less than the original.
  - Source: [OWASP user privacy](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html)
- [ ] **SEC-11** · should · web · Set a strict content security policy, without inline script.
  - Why: It limits what an injected script can do.
  - Source: [OWASP content security policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [ ] **SEC-12** · should · data, web · Escape cells that start with `=`, `+`, `-` or `@` in spreadsheet exports.
  - Why: The spreadsheet would run them as formulas.
  - Source: [OWASP CSV injection](https://community.owasp.org/attacks/CSV_Injection)
- [ ] **SEC-13** · should · all · Create files with private data readable by the owner only.
  - Why: Default permissions are often wide.
  - Source: [Python os module](https://docs.python.org/3/library/os.html)
- [ ] **SEC-14** · should · all · Use well-known cryptography through a high-level library. Keep keys apart from the data.
  - Why: Home-made cryptography fails quietly.
  - Source: [OWASP cryptographic storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html)
- [ ] **SEC-15** · should · all · Map the app to the ASVS chapters that apply, and record met, gap or not applicable.
  - Why: It turns "is it secure?" into a list.
  - Source: [OWASP ASVS 5.0](https://asvs.owasp.org/)
- [ ] **SEC-16** · should · web, api · Publish a `security.txt` file.
  - Why: Researchers look there first.
  - Source: [RFC 9116](https://www.rfc-editor.org/rfc/rfc9116.html)
- [ ] **SEC-17** · should · all · Give people and programs the least access that works, and review it on a schedule.
  - Why: It limits the damage of any one mistake.
  - Source: [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [ ] **SEC-18** · should · all · If some words or names must never be published, check for them before each push, and keep the list outside the repo.
  - Why: A list inside the repo publishes the very words it guards.
  - Source: field experience
- [ ] **SEC-19** · should · web, api, data · Check infrastructure and deployment input for unexpected values.
  - Why: A wrong variable can open a port or drop a database.
  - Source: field experience
- [ ] **SEC-20** · later · web, api · Have someone outside the team test it before the first sensitive use.
  - Why: You can't see your own assumptions.
  - Source: field experience

## Look for

Signs that something here has gone wrong:

* Default accounts and sample keys.
* Security headers set on one page only.
* Exemptions in scanner settings with no reason or end date.

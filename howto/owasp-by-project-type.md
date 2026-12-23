# OWASP by project type

Three lists, and what each means for your kind of project. *Full* means go through it item by item, *part* means only some items apply, and a dash means it is rarely relevant.

## OWASP Top 10:2025

[The Top 10](https://top10.owasp.org/2025/) is for orientation. It isn't a test plan.

| Category | First things to check | Checklist |
| --- | --- | --- |
| A01 Broken Access Control | Deny by default, check each record, file permissions | API-01, API-02, SEC-13 |
| A02 Security Misconfiguration | Default accounts, open ports, detailed errors, missing headers | SEC-11, API-07 |
| A03 Software Supply Chain Failures | Lock file, pinned actions, release age, bill of materials | DEP-01, DEP-02, DEP-05, DEP-07 |
| A04 Cryptographic Failures | TLS checks on, password hashing, keys apart from data | SEC-05, SEC-09, SEC-14 |
| A05 Injection | Parameters for SQL and shells, formulas in exports | CODE-06, SEC-12 |
| A06 Insecure Design | Threat sketch, limits, abuse cases | PLAN-10, API-06 |
| A07 Authentication Failures | Proven login, session limits, stop on expiry | SEC-04, SEC-06, SEC-07 |
| A08 Software or Data Integrity Failures | Signed releases and updates, checked backups | REL-06, DEP-14 |
| A09 Security Logging and Alerting Failures | Events, masking, tamper protection, tested alerts | LOG-01, LOG-14, LOG-17 |
| A10 Mishandling of Exceptional Conditions | No swallowed errors, full rollback, one handler | CODE-05, TEST-04, LOG-12 |

## OWASP ASVS 5.0

[ASVS](https://asvs.owasp.org/) is the detailed list, with three levels. Level 1 is the sensible first goal. It is written for web apps, so tools and libraries use only parts of it.

| Chapter | Web and API | Command line and data | Mobile and desktop | AI features |
| --- | --- | --- | --- | --- |
| V1 Encoding and Sanitization | full | part | part | full |
| V2 Validation and Business Logic | full | part | part | full |
| V3 Web Frontend Security | full | - | part | part |
| V4 API and Web Service | full | - | part | part |
| V5 File Handling | full | full | part | part |
| V6 Authentication | full | part | part | part |
| V7 Session Management | full | part | part | part |
| V8 Authorization | full | part | part | full |
| V9 Self-contained Tokens | part | - | part | - |
| V10 OAuth and OIDC | part | - | part | part |
| V11 Cryptography | part | part | part | - |
| V12 Secure Communication | full | part | full | full |
| V13 Configuration | full | full | part | full |
| V14 Data Protection | full | full | full | full |
| V15 Secure Coding and Architecture | full | full | full | full |
| V16 Security Logging and Error Handling | full | full | part | full |
| V17 WebRTC | part | - | part | - |

The columns are this playbook's own reading, not OWASP's. For mobile apps, use [MASVS](https://mas.owasp.org/MASVS/) first.

## OWASP Top 10 for LLM Applications 2026

[The list](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) applies as soon as a model reads or writes something in your product.

| Risk | First things to do |
| --- | --- |
| LLM01 Prompt Injection | Treat all content as untrusted, and limit what the model can do |
| LLM02 Sensitive Information Disclosure | Send only the fields you need, and check the reader's rights before retrieval |
| LLM03 Excessive Agency | Few tools, least access, a person's yes before anything that can't be undone |
| LLM04 Supply Chain | Pin models, packages and gateways, and delay updates |
| LLM05 Data and Model Poisoning | Know where training and search data comes from, and who may change it |
| LLM06 Unbounded Consumption | Limits on tokens, steps, time and money for each user |
| LLM07 Misinformation | Show sources, evaluate on real cases, say when there is no answer |
| LLM08 Hidden Context Exposure | Assume users can read the system prompt, and keep secrets out of it |
| LLM09 Vector and Embedding Weaknesses | Keep tenants apart, and delete vectors with their source |
| LLM10 Improper Output Handling | Escape and check output before a browser, shell or database gets it |

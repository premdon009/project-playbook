# AI and LLM apps

For products that call a language model. Models and prices change every few months, so this file links to the pages that list them. See also [shared layers](shared-layers.md) and, for coding with AI tools, [AI-assisted work](../checklists/17-ai.md).

Start with a single call. Add retrieval when the model lacks facts, tools when it must act, and an agent only when the steps can't be known beforehand.

### Model and SDK
- **Default:** [Claude API](https://platform.claude.com/docs/en/models/overview) through the official SDK. Start with the current Opus model, get the quality right, then test whether a smaller model passes the same evaluation.
- **Alternatives:** [Ollama](https://docs.ollama.com/) to run open models on your own machine; [vLLM](https://docs.vllm.ai/en/latest/) to serve them to many users.
- **Don't use the default when:** data may not leave your network, or a rule or a small classic model does the job. Read how long the provider keeps your data before you send any.
- **Licence:** Claude API is a paid service under its own terms, its SDKs for Python, TypeScript, Go, Java and Ruby are Apache-2.0; Ollama MIT; vLLM Apache-2.0. Each open model has its own licence.
- **Checked:** 2026-12-23

### Structured output and tools
- **Default:** the provider's own [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) and strict tool definitions, because the reply then fits your schema.
- **Alternatives:** [Pydantic AI](https://pydantic.dev/docs/ai/overview/) for typed calls to several providers.
- **Don't use the default when:** free text is the product. Always check why the model stopped: a cut-off or refused reply can still look like data.
- **Licence:** structured outputs are part of the paid service; Pydantic AI MIT.
- **Checked:** 2026-12-23

### Gateway to several models
- **Default:** none. Put the calls behind one small module of your own.
- **Alternatives:** [LiteLLM](https://docs.litellm.ai/) when several teams need shared keys, budgets and logs.
- **Don't use the default when:** you must switch providers at run time or bill per team. A gateway sees every prompt and holds every key, so guard it like a password store. Two LiteLLM releases were [malicious in March 2026](https://docs.litellm.ai/blog/security-update-march-2026), which is one more reason to pin versions and delay updates.
- **Licence:** LiteLLM MIT with a separately licensed enterprise folder.
- **Checked:** 2026-12-23

### Connecting tools and data
- **Default:** plain functions in your code, offered to the model as tools.
- **Alternatives:** [Model Context Protocol](https://modelcontextprotocol.io/specification/2026-07-28) when the same tools must serve several AI clients.
- **Don't use the default when:** other products should use your tools. Give each tool the least access that works, and treat what it returns as untrusted text.
- **Licence:** Model Context Protocol MIT, moving to Apache-2.0.
- **Checked:** 2026-12-23

### Agents
- **Default:** a short loop of your own around the SDK, with a limit on steps, time and cost.
- **Alternatives:** [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) for long flows with saved state; [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) when the provider should run the loop and the sandbox.
- **Don't use the default when:** runs last hours and must survive a restart. If you can draw the steps, write a normal workflow and no agent.
- **Licence:** LangGraph MIT; Managed Agents is a paid service under its own terms.
- **Checked:** 2026-12-23

### Search over your documents
- **Default:** PostgreSQL with [pgvector](https://github.com/pgvector/pgvector) next to normal text search, because rights, backups and joins stay in one place.
- **Alternatives:** [Qdrant](https://qdrant.tech/documentation/) for very large collections or heavy filtering.
- **Don't use the default when:** all documents fit in the prompt. Send them whole and use [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). Check the reader's rights before the text reaches the model.
- **Licence:** pgvector PostgreSQL Licence; Qdrant Apache-2.0.
- **Checked:** 2026-12-23

### Evaluation
- **Default:** [promptfoo](https://www.promptfoo.dev/docs/intro/) with 30 or more real cases, run on every change of prompt or model.
- **Alternatives:** [Inspect](https://inspect.aisi.org.uk/) for agents and longer tasks; [DeepEval](https://deepeval.com/docs/introduction) if you want evaluations inside pytest.
- **Don't use the default when:** code can check the answer exactly. A plain test is cheaper and firmer than a model as judge.
- **Licence:** promptfoo MIT; Inspect MIT; DeepEval Apache-2.0.
- **Checked:** 2026-12-23

### Tracing and cost
- **Default:** one structured log line per call with request id, model, token counts, cached tokens, duration, stop reason and cost, using the [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai) names.
- **Alternatives:** [Langfuse](https://langfuse.com/docs) for traces with prompts and scores; [Phoenix](https://arize.com/docs/phoenix) for local analysis.
- **Don't use the default when:** you must follow agents through many steps. Mask personal data before a prompt is stored anywhere.
- **Licence:** OpenTelemetry GenAI Apache-2.0; Langfuse MIT outside its `ee` folders; Phoenix Elastic License 2.0, which is source-available.
- **Checked:** 2026-12-23

### Removing personal data
- **Default:** don't send it: pick the fields you need and replace names and numbers with placeholders.
- **Alternatives:** [Presidio](https://microsoft.github.io/presidio/) to find personal data in free text.
- **Don't use the default when:** the text is free-form. No detector finds everything, so test it on your own kind of text.
- **Licence:** Presidio MIT.
- **Checked:** 2026-12-23

### Security guidance
- **Default:** [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/). See the table in [OWASP by project type](../howto/owasp-by-project-type.md).
- **Alternatives:** [OWASP prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) for the most common attack.
- **Don't use the default when:** never skip it. No filter stops every injection, so limit what the model is able to do.
- **Licence:** OWASP Top 10 for LLM Applications 2026 and OWASP prompt injection prevention are both CC BY-SA 4.0.
- **Checked:** 2026-12-23

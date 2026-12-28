# Architecture

## Design intent

One platform-independent knowledge library with modular Skills, role-based Agents, executable workflow Commands, and supporting Knowledge. Platform integrations are adapters, not the source of truth.

## Layers

1. **Core** — orchestration rules, strategic profile, and shared thinking principles.
2. **Agents** — core reasoning roles and specialist roles.
3. **Skills** — reusable capabilities, each with one primary responsibility.
4. **Commands** — repeatable workflows that invoke one or more Skills.
5. **Knowledge** — frameworks, methodologies, principles, and references.
6. **Integrations** — platform-specific loading and invocation guidance.

## Eight primary Skill domains

- **01-strategy-business — Strategy & Business:** 18 Skills.
- **02-research-insights — Research & Insights:** 18 Skills.
- **03-product-experience-design — Product & Experience Design:** 47 Skills.
- **04-service-customer-experience — Service & Customer Experience:** 4 Skills.
- **05-design-systems-technology — Design Systems & Technology:** 13 Skills.
- **06-analytics-experimentation — Analytics & Experimentation:** 10 Skills.
- **07-leadership-organization — Leadership & Organization:** 27 Skills.
- **08-communication-design-ops — Communication & Design Operations:** 35 Skills.

## Agent model

- Core agents: Orchestrator, Strategist, Critic, Executor, Analyst, Storyteller.
- Specialist agents: 11 preserved source roles.
- Analyst and Storyteller are marked `proposed` because the source describes them as future extensions, not fully specified active agents.
- The strategic profile is a cross-cutting behavioral profile, not an additional agent.

## Activation flow

1. Orchestrator classifies the request and identifies the desired outcome.
2. Strategist frames context and the underlying problem when strategic understanding is needed.
3. Specialist agents are selected for domain-specific work.
4. Skills are loaded selectively according to their `description`, `When to Use`, inputs, and task requirements.
5. Critic challenges consequential assumptions and recommendations.
6. Analyst supports evidence interpretation when relevant.
7. Executor defines implementation, ownership, metrics, and timing.
8. Storyteller packages the result for its audience when communication is required.

This is a flexible routing model, not a mandatory linear chain for every request.

## Skill file contract

Each Skill uses a folder containing `SKILL.md`, with frontmatter fields:
- `name`
- `description`
- `category`
- `type`
- `version`
- `status`
- `source_repository`
- `source_path`

The source body is preserved. Future Skills should additionally document purpose, activation conditions, inputs, method, outputs, quality criteria, related Skills, and references where applicable.

## Platform strategy

The canonical content is Markdown and YAML frontmatter. Platform folders contain guidance only:
- `generic/`: platform-neutral discovery and routing.
- `chatgpt/`: instructions for importing or referencing the library in a ChatGPT Project or custom agent environment; not a native executable plugin.
- `claude/`: guidance for adapting folder-based Skills and commands to Claude Code conventions.
- `gemini/`: guidance for adapting the library to Gemini CLI or extensions.

Platform-specific source files are preserved in `source_archive/`. Adapters must not silently rewrite canonical Skill content.

## Preservation and traceability

`source_archive/` contains the original source files from both repositories, excluding macOS metadata. `MIGRATION_MAP.csv` maps every source Skill, Agent, and Command to its canonical destination.

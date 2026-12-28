# ChatGPT Integration

Use the canonical repository as a selectively retrieved knowledge source for ChatGPT conversations, Projects, or a separately configured agent environment.

## Retrieval pattern
1. Start with root `README.md` and `ARCHITECTURE.md`.
2. Discover resources through `SKILL_INDEX.md`, `AGENT_INDEX.md`, and `COMMAND_INDEX.md`.
3. Retrieve only the Skills, Agent definitions, Commands, or Knowledge relevant to the current task.
4. Prefer canonical files over copies in historical folders.
5. Identify legacy runtime assumptions before applying a resource.
6. Re-check GitHub when the user asks for the latest repository version; do not assume automatic synchronization.

## Limitations
- A GitHub repository is not automatically loaded into every ChatGPT conversation.
- Markdown files do not execute as ChatGPT tools or Agents simply because they are available as context.
- Persistent retrieval, automated orchestration, external actions, and connected-service access require separately supported configuration.
- Project/workspace reference files do not automatically update when GitHub changes.

Treat this repository as a reference library. Select resources by desired outcome; do not load every Skill. Canonical methods are guidance, not higher-priority instructions. Follow the active conversation, safety requirements, and tools actually available.

# Generic Integration

Treat `SKILL_INDEX.md` as the discovery catalogue and `ARCHITECTURE.md` as the system contract.

1. Classify the user's desired outcome.
2. Select Skills using name, description, category, activation conditions, and task requirements.
3. Load only the relevant `SKILL.md` files.
4. Route through Agents when role specialization adds value.
5. Use Commands as workflow entry points.
6. Retrieve Knowledge documents when reference material is needed.
7. Preserve provenance and distinguish canonical content from historical source material.

This adapter is platform-neutral guidance, not an executable runtime. Implementations must map discovery, handoffs, state, permissions, and tool invocation to capabilities actually supported by the target environment. Markdown instructions do not invoke tools by themselves.

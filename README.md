# Strategic Experience & Product Intelligence

A unified, platform-adaptable library of Skills, Agents, Commands, and design/product knowledge.

## What's included

- 172 source Skills, reorganized into eight primary domains.
- 11 specialist Agents preserved as distinct roles.
- 6 core Agent definitions: 4 grounded in the original multi-agent model and 2 proposed extensions.
- 46 Commands preserved and grouped by workflow domain.
- Core strategic profile and multi-agent operating model.
- Semantic review, inventories, and migration traceability.
- Original source repositories preserved in `source_archive/`.

## Start here

1. Read `ARCHITECTURE.md`.
2. Use `SKILL_INDEX.md` to discover capabilities.
3. Use `AGENT_INDEX.md` to understand agent roles.
4. Use `COMMAND_INDEX.md` to discover workflows.
5. Review `SEMANTIC_REVIEW.md` before deciding to merge related Skills.
6. Use `MIGRATION_MAP.csv` to trace each canonical file to its source.

## Important consolidation decision

No Skill was deleted or automatically merged. Text similarity surfaced review candidates, but similar content can represent different responsibilities or workflow stages. Preserve first; consolidate only after semantic review.

## Compatibility

The canonical library is platform-neutral Markdown. Platform-specific setup is documented in `integrations/`. It is not, by itself, a pre-installed ChatGPT plugin or a ready-to-run agent deployment.

# Strategic Experience & Product Intelligence

A modular, platform-adaptable library for strategic thinking and the design, research, delivery, and governance of products and services.

## Baseline inventory
- 172 canonical Skills across eight domains.
- 11 specialist source records (10 operational Agent definitions and one conceptual reference).
- 6 core Agent definitions: 4 active and 2 proposed.
- 46 Commands.
- Inventories, semantic review, migration traceability, and platform adapter guidance.

## Start here
1. [Architecture](ARCHITECTURE.md)
2. [Operating Instructions](INSTRUCTIONS.md)
3. [Skill Index](SKILL_INDEX.md), [Agent Index](AGENT_INDEX.md), [Command Index](COMMAND_INDEX.md)
4. [Documentation Standards](DOCUMENTATION_STANDARDS.md)
5. [Quality Review](QUALITY_REVIEW.md)
6. [Migration Map](MIGRATION_MAP.csv)

## Canonical source and precedence
Maintained root-level folders are canonical. `source_archive/` preserves original source repositories. `olderfiles/` is a historical snapshot, not a competing source of truth. `integrations/` contains runtime-specific adaptation guidance. When copies differ, use the canonical file and consult the migration map for provenance.

## Artifact distinctions
- **Agent:** role, responsibilities, judgment boundaries, expected outputs.
- **Skill:** reusable capability or method.
- **Command:** repeatable workflow entry point.
- **Knowledge:** reference material.
- **Integration:** platform-specific loading and invocation guidance.

No Skill was automatically deleted or merged based only on textual similarity. Similarity is a review signal, not proof of duplication.

## Compatibility
The repository is a reference library, not a pre-installed ChatGPT plugin, live synchronized knowledge source, or ready-to-run agent deployment. Runtime execution requires separately configured integrations, tools, permissions, and state management. Some legacy source-derived Skills may still contain runtime-specific assumptions; see [Quality Review](QUALITY_REVIEW.md).

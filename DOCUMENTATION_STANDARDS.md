# Documentation Standards

## General
- Use UTF-8 Markdown for every `.md` file.
- Use clear headings, descriptive filenames, and repository-relative links.
- Keep canonical methods independent of platform-specific tool calls.
- Distinguish Agent, Skill, Command, Knowledge, and Integration.
- Record source provenance and limitations.

## Metadata
Canonical Skills require valid YAML frontmatter with `name`, `description`, `category`, `type`, `version`, `status`, `source_repository`, and `source_path`. Agent definitions should identify name, type, layer, status, and version where applicable. Controlled statuses: draft, proposed, active, deprecated, archived, reference.

## Platform-specific content
Declare platform scope when a resource depends on a particular runtime. Explain the dependency near the beginning and provide a platform-neutral alternative where possible. Do not make platform-specific onboarding mandatory for unrelated tasks.

## Links and change management
Use relative links inside the repository and verify paths. Update indexes, inventories, counts, migration provenance, and CHANGELOG when resources change. Preserve archives; do not silently overwrite historical source material.

## Quality checklist
Before marking a resource Active, verify purpose, activation conditions, inputs, outputs, boundaries with related resources, dependencies, platform assumptions, links, and a practical example or test where possible.

# Architecture

## Design intent
Maintain one canonical, platform-adaptable knowledge library connecting strategic reasoning with product, experience, service, research, technology, leadership, and operations. Integrations are adapters, not alternative sources of truth.

## Information model
| Entity | Definition | Typical artifact |
|---|---|---|
| Core | Shared operating principles and orchestration | `core/*.md` |
| Agent | Role with responsibilities, judgment boundaries, inputs, outputs | `agents/**` |
| Skill | Reusable method or capability | `skills/**/SKILL.md` |
| Command | Repeatable workflow combining resources | `commands/**/*.md` |
| Knowledge | Frameworks, models, and reference material | `knowledge/**` |
| Integration | Runtime-specific loading and invocation guidance | `integrations/**` |

## Skill domains
| Domain | Skills |
|---|---:|
| 01 Strategy & Business | 18 |
| 02 Research & Insights | 18 |
| 03 Product & Experience Design | 47 |
| 04 Service & Customer Experience | 4 |
| 05 Design Systems & Technology | 13 |
| 06 Analytics & Experimentation | 10 |
| 07 Leadership & Organization | 27 |
| 08 Communication & Design Operations | 35 |
| **Total** | **172** |

Each Skill has one primary home. Cross-domain relevance belongs in links and metadata, not duplicate files.

## Agent status
**Active core:** Orchestrator, Strategist, Critic, Executor.  
**Proposed core extensions:** Analyst, Storyteller. Do not present these as active runtime agents until activation rules, interfaces, and evaluation have been tested.  
**Specialist records:** 10 operational Agent definitions and one conceptual reference paper; see `AGENT_INDEX.md`.

## Conditional routing
The Orchestrator starts from the desired outcome and selects the smallest useful set of resources. Strategist, specialist roles, Critic, Analyst, Executor, and Storyteller are activated only when their contribution is material. This is not a mandatory linear chain.

## File contracts
Skills require YAML frontmatter: `name`, `description`, `category`, `type`, `version`, `status`, `source_repository`, `source_path`. New or substantially revised Skills should document purpose, activation, inputs, method, outputs, quality criteria, limitations, and related resources.

Agents should state purpose, status, responsibilities, operating rules, inputs, outputs, handoff contract, and provenance. Commands should state trigger, outcome, prerequisites, steps, resources, output, and completion criteria. Knowledge documents should identify source, intended use, limitations, and related resources.

## Platform neutrality
Canonical content should not assume a specific runtime, local filesystem, tool name, dispatch syntax, or UI interaction. Put unavoidable runtime-specific behaviour in `integrations/`, label platform scope, and state limitations. Do not silently rewrite canonical methods for a platform.

## Preservation and lifecycle
- `source_archive/`: original source record.
- `olderfiles/`: historical working snapshot.
- Root folders: maintained canonical library.
- `MIGRATION_MAP.csv`: provenance mapping.

Lifecycle: Draft → Review → Active → Deprecated → Archived. Mark Active only after structure, references, activation conditions, and runtime assumptions are reviewed.

## Validation
Check frontmatter, unique names, valid categories, index paths, counts, internal links, provenance, status consistency, runtime assumptions, and archive separation. Structural checks do not prove methodological quality or runtime compatibility; those require expert review and execution tests.

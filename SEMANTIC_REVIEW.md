# Semantic Review & Consolidation Decisions

## Method

Compared the text of all 172 Skill files using TF-IDF with unigram/bigram features and cosine similarity. Similarity is a triage signal, not proof of duplication. No exact-content duplicates were detected. No Skills were automatically deleted or merged.

## Highest-priority relationships

| Similarity | Skill A | Skill B | Recommended treatment |
|---:|---|---|---|
| 0.456 | `design-memory` | `design-taste` | Keep separate; define boundary between persistent project context and aesthetic preference. |
| 0.453 | `design-memory` | `design-retrospective` | Keep separate; connect memory capture to retrospective learning. |
| 0.408 | `design-state` | `using-designpowers` | Review platform-specific coupling; separate generic project state from welcome/workflow instructions. |
| 0.402 | `design-debt-tracker` | `design-debt-audit` | Keep separate but connect: audit identifies debt; tracker manages it over time. |
| 0.382 | `design-taste` | `designpowers-critique` | Keep separate; taste preference and critique framework are distinct. |
| 0.363 | `law-of-proximity` | `law-of-common-region` | Keep separate; related Gestalt principles with different grouping cues. |
| 0.359 | `design-retrospective` | `using-designpowers` | Keep separate; retrospective is a learning method, workflow onboarding is operational. |
| 0.352 | `token-architecture` | `design-token` | Keep separate; architecture/governance vs token definition and use. |
| 0.350 | `design-taste` | `inspiration-scouting` | Keep separate; aesthetic judgment vs discovery of references. |
| 0.348 | `typography-scale` | `critique-typography` | Keep separate; creation/specification vs evaluation. |
| 0.347 | `taste-feedback` | `design-taste` | Keep separate; feedback checkpoints vs aesthetic preference model. |
| 0.345 | `taste-feedback` | `design-memory` | Keep separate; feedback collection vs persistence of learned context. |
| 0.336 | `design-token-audit` | `design-token` | Keep separate; audit vs token system design. |
| 0.336 | `motion-choreography` | `motion-system` | Keep separate; animation choreography vs system-level motion rules. |
| 0.335 | `dark-mode-design` | `theming-system` | Keep separate; dark theme implementation vs multi-theme architecture. |
| 0.330 | `animation-principles` | `motion-system` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.326 | `design-memory` | `using-designpowers` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.323 | `design-debate` | `using-designpowers` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.314 | `design-retrospective` | `design-taste` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.313 | `motion-choreography` | `animation-principles` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.311 | `design-memory` | `inspiration-scouting` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.298 | `journey-map` | `experience-map` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.297 | `token-architecture` | `theming-system` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.295 | `design-discovery` | `using-designpowers` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.294 | `design-taste` | `using-designpowers` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.294 | `design-impact-reporting` | `metrics-definition` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.291 | `information-architecture` | `navigation-patterns` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.289 | `empathy-map` | `user-persona` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.286 | `usability-test-plan` | `test-scenario` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.277 | `design-discovery` | `design-strategy` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.275 | `visual-hierarchy` | `critique-visual-hierarchy` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.274 | `design-discovery` | `design-state` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.273 | `design-discovery` | `design-taste` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.271 | `design-retrospective` | `designpowers-critique` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.266 | `design-system-alignment` | `design-token` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.264 | `design-debt-tracker` | `verification-before-shipping` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.264 | `experience-map` | `service-blueprint` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.263 | `design-debt-tracker` | `design-retrospective` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.262 | `design-system-alignment` | `token-architecture` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.261 | `adaptive-interfaces` | `dark-mode-design` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.261 | `accessibility-audit` | `accessibility-test-plan` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.257 | `concept-selection` | `parallel-concepts` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.257 | `case-study` | `presentation-deck` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.256 | `using-designpowers` | `designpowers-critique` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.255 | `taste-feedback` | `design-retrospective` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.253 | `law-of-similarity` | `law-of-proximity` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.253 | `design-memory` | `designpowers-critique` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.248 | `design-debt-tracker` | `designpowers-critique` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.248 | `taste-feedback` | `using-designpowers` | Review boundary and cross-link; do not merge based on text similarity alone. |
| 0.247 | `design-discovery` | `writing-design-plans` | Review boundary and cross-link; do not merge based on text similarity alone. |

## Consolidation decisions

- **Exact duplicates:** none detected.
- **Automatic merges:** none. This is deliberate: the top overlaps often represent adjacent stages or different scopes.
- **High-priority manual review:** the pairs above, especially design debt, design tokens, taste/design memory, motion, theming, and typography.
- **Agent/Skill boundary:** `inspiration-scout` remains an Agent; `inspiration-scouting` remains a Skill. Similar names do not justify merging different entity types.
- **Command/Skill boundary:** Commands remain workflows and Skills remain reusable capabilities.

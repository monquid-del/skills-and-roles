# Skills & Roles Framework

> An enterprise-grade, multi-agent operational framework designed to drive process innovation, systematic critique, and strategic alignment across UX, Service Design, Corporate Strategy, and Customer Experience (CX).

---

## 🎯 Executive Overview

The **Skills & Roles** system provides an executive-level blueprint for leading experience design, governance, and organizational transformation. Built to challenge legacy workflows, encourage rigorous design critique, and catalyze process innovation, this framework equips design leaders and cross-functional teams with actionable commands, competency matrices, and agentic workflows.

It establishes a unified operating language across four critical experience dimensions:
1. **User Experience (UX):** Digital/physical interface interactions, usability, and system feedback loops.
2. **Service Design:** End-to-end front-stage and back-stage operational workflows and service blueprints.
3. **Corporate Strategy:** Strategic business cases, investment priorities, organizational design, and governance.
4. **Customer Experience (CX):** Holistic customer journeys, brand perception, support ecosystems, and long-term retention.

---

## 💡 Innovation & Process Critique Engine

This repository enforces systematic critique and continuous process innovation through dedicated evaluation protocols:

* **Design Debates & Critiques:** Standardized frameworks (`skills/design-debate/`, `skills/designpowers-critique/`) to evaluate work against business objectives, user value, and operational feasibility.
* **Design Debt & Process Tracking:** Systematic identification of systemic debt, broken handoffs, and operational bottlenecks (`skills/design-debt-tracker/`).
* **Synthetic & Continuous Validation:** Proactive testing of strategies and service models using synthetic feedback and usability heuristics (`skills/synthetic-user-testing/`, `more skills/heuristic-evaluator/`).

---

## 🏛 Strategic Pillars & Capabilities

| Pillar | Executive Focus | Core Capabilities & Skills |
| :--- | :--- | :--- |
| **`design-strategy/`** | Vision, ROI & Innovation | Design Vision, Investment Case, Org Design Principles, Prioritization at Scale, Strategy Docs. |
| **`leadership-craft/`** | Change & Executive Maturity | Change Leadership, Conflict Resolution, Leadership Ethics, Mentorship, Self Leadership. |
| **`operating-cadence/`** | Governance & Execution | Decision Frameworks, Delegation Models, Scaled Design Reviews, Operating Rhythms. |
| **`org-influence/`** | Executive Advocacy | Design Advocacy, Executive Narrative, Influence Mapping, Managing Up, Securing Resources. |
| **`people-management/`**| Talent & Career Growth | Career Ladders, Growth Plans, One-on-Ones, Performance Reviews, Feedback Delivery. |
| **`team-building/`** | Capability & Culture | Hiring Loops, Job Specifications, Onboarding, Portfolio Reviews, Psychological Safety, Team Topologies. |

---

## 📐 Detailed Response & Output Protocols Matrix

To ensure consistency, depth, and rigor across all organizational interactions, responses and deliverables generated through this framework must adhere to structured templates based on the specific domain:

| Experience Domain | Focus Area | Detailed Response Structure |
| :--- | :--- | :--- |
| **User Experience (UX)** | Interface, Interaction & Accessibility | 1. **Problem Statement & Heuristic Audit**<br>2. **User Intent & Cognitive Load Assessment**<br>3. **Interaction Patterns & Token Architecture**<br>4. **Accessibility & State Coverage** (Error, Empty, Loading)<br>5. **Measurable UX KPIs** |
| **Service Design** | Blueprinting, Operations & Handoffs | 1. **Front-Stage User Journey Mapping**<br>2. **Back-Stage Process & Technology dependencies**<br>3. **Operational Bottlenecks & Friction Points**<br>4. **Cross-Departmental Handshake Protocol**<br>5. **Service Efficiency Metrics** |
| **Corporate Strategy** | ROI, Organizational Alignment & Growth | 1. **Executive Summary & Business Case**<br>2. **Strategic Rationale & Market Opportunity**<br>3. **Resource & Capital Allocation Plan**<br>4. **Organizational Impact & Risk Mitigation**<br>5. **Financial & Strategic ROI (KPIs/OKRs)** |
| **Customer Experience (CX)** | Omnichannel Journeys & Retention | 1. **Holistic Journey Alignment** (Pre-purchase to Support)<br>2. **Brand & Value Proposition Consistency**<br>3. **Customer Friction & Drop-Off Audit**<br>4. **Omnichannel Touchpoint Optimization**<br>5. **LTV, CSAT, & NPS Impact Analysis** |

---

## 📂 Repository Structure

skills-and-roles/
├── design-strategy/        # Business alignment, investment cases, and strategic vision
├── leadership-craft/       # Change management, conflict resolution, and ethics
├── operating-cadence/      # Operating rhythms, review cadences, and decision trees
├── org-influence/          # Executive narratives, influence mapping, and advocacy
├── people-management/      # Growth plans, performance rubrics, and career ladders
├── team-building/          # Hiring loops, onboarding plans, and team topologies
├── skills/                 # Tactical craft skills (Tokens, Accessibility, UX, State Logic)
├── more skills/            # Specialist roles (Strategist, Builder, Motion, Critic, Scout)
├── profile/                # Multi-agent system profiles & AI critique engines
└── scripts/                # Automated compilation tools (build-gemini.sh)

---

## ⚡ Command Workflows

Quick-reference commands to execute standardized operational workflows:

* **Process Innovation & Critique:** `operating-cadence/commands/run-design-review.md`, `leadership-craft/commands/lead-change.md`
* **Strategy & Case Building:** `design-strategy/commands/make-the-case.md`, `design-strategy/commands/set-strategy.md`
* **Resource & Executive Alignment:** `org-influence/commands/build-narrative.md`, `org-influence/commands/secure-resources.md`
* **Team & Talent Ops:** `team-building/commands/open-a-role.md`, `people-management/commands/prep-one-on-one.md`

---

## 🤖 Multi-Agent AI System Integration

This repository includes profile configurations (`profile/strategic_agent_profile.md`, `profile/multi_agent_system.md`) designed to power AI-driven design critiques, strategic planning, and automated workflow evaluations.

### Building & Deploying Agent Bundles
Run the build script to bundle agent configurations into your AI tools:

```bash
chmod +x scripts/build-gemini.sh
./scripts/build-gemini.sh

# English Specification Master Index

[简体中文](../zh-CN/README.md) | [English](./README.md)

> What this file solves: Serves as a navigation index for the English specification set, listing the responsibility, domain, and reading path of all 68 specifications for on-demand access.

> This repository is the first implementation case of its own specification set: this index and every document in this directory follow the specification set and pass its structural checks.


## 1. General Principles and Governance (10 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Lifecycle Mapping Table](./lifecycle-mapping-table.md) | Maps specifications to the eight phases of the project lifecycle, providing entry conditions, outputs, and exit gates |
| [Specification Selection Guide](./specification-selection-guide.md) | Provides criteria for tailoring specifications and combinations by project type, team size, and release stage |
| [Roles and Responsibilities](./roles-and-responsibilities.md) | Defines performer identity, responsibility boundaries, trigger conditions, scope of application, and hard constraints |
| [Execution Process](./execution-process.md) | Defines the phases from initiation to delivery, entry conditions, deliverables, and questioning rules |
| [Hard Rules](./hard-rules.md) | Defines 12 inviolable rules whose violation blocks push |
| [Prohibited Practices](./prohibited-practices.md) | Aggregates all prohibited behaviors that must not be violated |
| [Glossary](./glossary.md) | Centrally defines technical terms and Chinese-English correspondences to ensure consistent expression |
| [Contribution Guide Specification](./contribution-guide-specification.md) | Defines the process and standards for external contributors participating in a project |
| [Code of Conduct Specification](./code-of-conduct-specification.md) | Defines the structure and enforcement mechanism of a community code of conduct |
| [Disclaimer](./disclaimer.md) | Defines the nature of the content, no-warranty clauses, user responsibilities, and limitation of liability, and explains the relationship with the MIT license |

## 2. Planning and Initiation (3 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Project Initiation and Requirements Specification](./project-initiation-and-requirements-specification.md) | Defines initiation elements, requirements collection, and scope definition |
| [Roadmap Specification](./roadmap-specification.md) | Defines roadmap fields, status labeling, and the non-commitment principle |
| [Information Collection and Templates](./information-collection-and-templates.md) | Defines required/optional fields, missing-item markers, and various templates |

## 3. Naming and Documentation (19 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Project Naming Specification](./project-naming-specification.md) | Defines repository naming rules, naming formulas, suffixes, and metadata |
| [Document Matrix](./document-matrix.md) | Defines the unique responsibility and strictly prohibited content of each deliverable document |
| [README Sections Specification](./readme-sections-specification.md) | Defines the 20 chapters that a README must contain and their content boundaries |
| [General Writing Specification](./general-writing-specification.md) | Defines register, accuracy, terminology, formatting, and a prohibition list |
| [Multilingual Specification](./multilingual-specification.md) | Defines bilingual Chinese-English file names, switching, and synchronization rules |
| [Features and Engineering Trade-offs Writing](./features-and-engineering-tradeoffs-guide.md) | Defines the five-paragraph key-features format and the ten categories of engineering trade-offs |
| [Changelog Specification](./changelog-specification.md) | Defines the user-facing version change record format |
| [API Documentation Specification](./api-documentation-specification.md) | Defines the structure and fields of complete API reference documentation |
| [README Template Research Report](./readme-template-research-report.md) | Records the research methodology, samples, and quantitative findings of top-project READMEs |
| [README Visual Layout Specification](./readme-visual-layout-specification.md) | Defines layout hierarchy and the use cases and placement of tables, screenshots, and GIFs |
| [Badge Specification](./badge-specification.md) | Defines Shields.io badge syntax, styles, colors, arrangement, and quantity |
| [README Category Adaptation Guide](./readme-category-adaptation-guide.md) | Defines chapter selection and visual emphasis differences for each project type |
| [README Standard Template](./readme-standard-template.md) | Provides a ready-to-use general README template and optional modules |
| [Disclaimer Template](./disclaimer-template.md) | Provides a copyable disclaimer template, placeholder definitions, and scenario variants |
| [Code of Conduct Template](./code-of-conduct-template.md) | Provides a copyable CODE_OF_CONDUCT template and graded enforcement measures |
| [Contribution Guide Template](./contribution-guide-template.md) | Provides a copyable CONTRIBUTING template with commands and PR self-check items |
| [SECURITY Template](./security-template.md) | Provides a copyable security policy template, reporting channels, and response timeframes |
| [Issue and PR Template Specification](./issue-and-pr-template-specification.md) | Defines the field design of structured Issue forms and PR self-check lists |
| [Development Manual Template Specification](./development-manual-template-spec.md) | Defines the skeleton of a "cloud-authored, locally executed" development manual, the task card format, and the handoff protocol |

## 4. Development and Engineering (12 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Code Style Specification](./code-style-specification.md) | Defines unified formatting and naming conventions |
| [Git Workflow and Branching Specification](./git-workflow-and-branching-specification.md) | Defines the branching model, naming, and merge strategy |
| [Commit Message Specification](./commit-message-specification.md) | Defines the Conventional Commits format |
| [Code Review Specification](./code-review-specification.md) | Defines PR review standards, responsibilities, and process |
| [Testing Specification](./testing-specification.md) | Defines test layering, coverage requirements, and execution standards |
| [Dependency Management Specification](./dependency-management-specification.md) | Defines dependency introduction, locking, updating, and security review |
| [Architecture Design Document Specification](./architecture-design-document-specification.md) | Defines how to write architecture documents and ADRs |
| [API Design Specification](./api-design-specification.md) | Defines consistency principles and conventions for interface design |
| [Database Design Specification](./database-design-specification.md) | Defines table structure, fields, indexes, and migration rules |
| [CI Workflow Specification](./ci-workflow-specification.md) | Defines workflow triggers, task splitting, caching, and security configuration |
| [Code Ownership Specification](./code-ownership-specification.md) | Defines CODEOWNERS syntax and review routing rules |
| [Accessibility Specification](./accessibility-specification.md) | Defines accessibility requirements for documentation and interfaces |

## 5. Quality and Compliance (10 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Audit Dimension Matrix](./review-dimension-matrix.md) | Defines 14 audit dimensions, checkpoints, and failure levels |
| [Sub-Agent Dispatch Contract](./sub-agent-dispatch-contract.md) | Defines the four elements and constraints of sub-agent dispatch |
| [Quality Gates](./quality-gate.md) | Defines three layers of gates and 14 delivery judgment criteria |
| [Quality Metrics Specification](./quality-metrics-specification.md) | Defines trackable quality metrics and their definitions |
| [Open Source Compliance Specification](./open-source-compliance-specification.md) | Defines dependency collection, license compatibility, and asset attribution |
| [THIRD-PARTY.md Specification](./third-party-specification.md) | Defines the seven parts of a THIRD-PARTY.md file and consistency requirements |
| [LICENSE Specification](./license-specification.md) | Defines SPDX labeling and full-text requirements for licenses |
| [Security and Privacy Specification](./security-and-privacy-specification.md) | Defines sensitive information protection, data privacy, and vulnerability reporting |
| [Audit Report Format](./audit-report-format.md) | Defines the sole delivery format and delivery order of audit reports |
| [Requirements Traceability Matrix Specification](./requirements-traceability-matrix-specification.md) | Defines bidirectional traceability from requirements to design, implementation, testing, and release, and coverage statistics |

## 6. Release and Operations (10 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Push and Release Specification](./push-and-release-specification.md) | Defines push actions, tags, incident handling, and push guidance |
| [Version Management Specification](./version-management-specification.md) | Defines semantic versioning rules and increment criteria |
| [Deployment and Rollback Specification](./deployment-and-rollback-specification.md) | Defines the deployment process and rollback mechanism |
| [Observability Specification](./observability-specification.md) | Defines logging, metrics, tracing, and alerting requirements |
| [Incident Response Specification](./incident-response-specification.md) | Defines incident classification, handling, communication, and retrospective processes |
| [Open Source Promotion Specification](./open-source-promotion-specification.md) | Defines promotion channels, release cadence, front-page materials, and community operations standards |
| [Migration Guide Specification](./migration-guide-specification.md) | Defines migration steps for breaking changes and release coordination |
| [Troubleshooting Specification](./troubleshooting-specification.md) | Defines the structure and entry writing of FAQ and troubleshooting documents |
| [Iteration Retrospective Specification](./iteration-retrospective-specification.md) | Defines the data, root causes, improvement actions, and closure verification of iteration retrospectives |
| [Legacy-Project Alignment Checklist](./legacy-project-alignment-checklist.md) | Defines item-by-item checks, judgement methods and acceptance records when bringing an existing project under this specification set |

## 7. AI and Machine Adaptation (4 specifications)

| File | Unique Responsibility |
| --- | --- |
| [Machine-Readable Metadata Specification](./machine-readable-metadata-specification.md) | Defines the metadata manifest structure for programmatic consumption |
| [Skill Authoring Specification](./skill-authoring-specification.md) | Defines the structure, triggering, and progressive loading of Skills |
| [MCP Tool Specification](./mcp-tool-specification.md) | Defines MCP tool interface design and description rules |
| [Agent Invocation and Prompt Specification](./agent-invocation-and-prompt-specification.md) | Defines Agent dispatch contracts and prompt writing |

The seven domains contain 68 specifications in total.

## Reading Paths

- **Determining the selection scope**: Specification Selection Guide → Lifecycle Mapping Table → the specification files for the corresponding phase.
- **Throughout the lifecycle**: Lifecycle Mapping Table → Project Initiation and Requirements Specification → Requirements Traceability Matrix Specification → Architecture Design Document Specification → Testing Specification → Deployment and Rollback Specification → Observability Specification → Iteration Retrospective Specification.
- **Quick push**: Hard Rules → Quality Gates → Push and Release Specification → Audit Report Format.
- **Generating documents from scratch**: Roles and Responsibilities → Execution Process → Information Collection and Templates → Document Matrix → README Sections Specification → Open Source Compliance Specification → Quality Gates.
- **Writing a README**: README Template Research Report → README Visual Layout Specification → Badge Specification → README Category Adaptation Guide → README Standard Template.
- **Full audit**: Audit Dimension Matrix → Sub-Agent Dispatch Contract → Hard Rules → Quality Gates → Audit Report Format.
- **Programmatic integration**: Machine-Readable Metadata Specification → Skill Authoring Specification / MCP Tool Specification / Agent Invocation and Prompt Specification.
- **Risk and liability boundaries**: Disclaimer → Disclaimer Template → SECURITY Template → Security and Privacy Specification → Open Source Compliance Specification.
- **Generating community governance files**: Contribution Guide Template → Code of Conduct Template → SECURITY Template → Disclaimer Template.

## Terminology Conventions

- **Must / Must not**: Mandatory requirement.
- **Should / Should not**: Recommended or prohibited; a deviation must be justified.
- **May**: Optional.
- **P0 / P1 / P2**: P0 blocks push; P1 must be fixed before push or registered as a to-do; P2 is a suggested optimization.

## Related Files

- Return to the repository front page: [../../README.md](../../README_EN.md)
- License: [../../LICENSE](../../LICENSE)

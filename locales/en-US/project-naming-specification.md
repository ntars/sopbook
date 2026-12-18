# Project Naming Specification

> What this file solves: Defines hard rules for repository names — characters, case, word splitting, length, semantics, and more — along with the naming formula, conventional suffixes, lookup process, and accompanying metadata requirements.

## 1. Hard Rules

| Rule | Requirement | Counterexample |
| --- | --- | --- |
| Character set | Only English letters, `0-9`, `-` (uppercase handled as an exception in the Case row) | `My_Proj`, `我的项目` |
| Case | Lowercase preferred: all-lowercase by default; uppercase may be kept only when a brand name or established abbreviation genuinely requires it, with a note in the README and consistent use across the repository | `MyProject` (no stated reason) |
| Word splitting | kebab-case, joined with `-` | `myproject`, `my_project` |
| Length | 2–25 characters | An excessively long concatenated name |
| Ending | A noun or ending with a morphological suffix | Ending with `-project`, `-test` |
| Version | No version number, year, or date | `tool-v2`, `app2024` |
| Non-informative words | `my`/`demo`/`test`/`new`/`tmp` are forbidden | `my-new-demo` |
| Uniqueness | Search once each on GitHub / npm / PyPI | Same name as a well-known library |
| Semantics | The name itself should read as "what it does" | `xyz`, `abc123` |

## 2. Naming Formula (Choose One of Four)

```text
<技术>-<对象>          vue-virtual-table      go-ratelimit
<对象>-<形态>          note-cli   image-api   config-loader
<动词>-<对象>          parse-markdown   sync-dotfiles
<领域>-<子领域>        web-ui-kit   data-pipeline
```

## 3. Conventional Suffixes

`-cli` command line / `-sdk` client library / `-api` `-server` server side / `-template` `-boilerplate` scaffolding / `-loader` `-parser` middleware / `-kit` component set / `-notes` `-guide` documentation / `dotfiles` configuration repository / `awesome-xxx` resource collection.

## 4. Naming Process

1. Write in one sentence "for whom the project solves what problem".
2. Take the core noun + form from that sentence and apply any formula from section 2.
3. Generate 3 candidates and check each for name collisions.
4. Choose the one that is most understandable without reading the README.
5. Do not write a non-ASCII display name into the repository name; place it after the first-line title in the README.

## 5. Accompanying Metadata

### 5.1 Repository Description

- Shares the same origin as the repository name and states three things: what it is (delivery form), for whom (target audience), and what it yields (a verifiable result). A description missing any of the three is incomplete.
- State the scope of applicability: when a specification, template or framework project applies to any technology stack, say "universal" or "stack-agnostic" outright, so readers can judge whether it fits instead of guessing.
- Numbers must be reproducible: specification, language and feature counts must match the repository and be reproducible from files or commands; unimplemented capabilities must not appear in the description — planned work belongs in the README roadmap.
- Bilingual merged format: the primary-language version comes first and the other language second, separated by a half-width vertical bar with one space on each side. The primary language is determined by the project's main audience and distribution context, and may differ from the translation master language. Examples (first: Chinese as primary language; second: English as primary language):

```text
轻量级 Go 命令行 JSON 处理工具 | A lightweight Go CLI for JSON processing
A lightweight Go CLI for JSON processing | 轻量级 Go 命令行 JSON 处理工具
```

- Length: the two language versions are each no more than 120 characters, with a combined total of no more than 350 characters (GitHub limit).
- Trade-off when the combined total exceeds the limit: compress the secondary-language version first and the primary-language version last — the primary language serves the main audience, so trimming it loses more; when compressing, first drop modifiers and repeated qualifiers, then merge synonymous phrasing, and finally keep an intact subject–predicate structure in both language versions.
- No line breaks, Markdown syntax, or emoji; end-of-sentence punctuation style must be consistent across the two languages (either always or never).
- Three places must agree: the "Repository Information" block at the top of the README, the repository About field, and the opening section of each language edition. Change one and update the rest with it; verify with `gh repo view --json description`.

### 5.2 Topics

- Use topics by relevance (GitHub cap: 20): cover the categories the project genuinely has first, then add more as needed — never stuff unrelated words just to fill the quota.
- Lowercase English, words joined with `-`, no spaces or special characters (GitHub lowercases topics automatically).
- Understand the five categories through the table below and pick those that actually apply (typically at least one per applicable category; inapplicable categories may be omitted):

| Category | Criterion | Examples |
| --- | --- | --- |
| Language | Primary implementation language or documentation format | `python`, `markdown` |
| Domain | The field the problem belongs to | `documentation`, `compliance` |
| Form | Form of the deliverable | `specification`, `cli`, `templates` |
| Ecosystem | Platform, protocol or client it attaches to | `github`, `mcp`, `ai-agents` |
| Scenario | Concrete usage scenario | `code-review`, `multilingual` |

- Keep one term per meaning: `specification`, `standards`, `engineering-standards`, `best-practices` and `guidelines` form one group — take at most two, so slots are not wasted on repeats.
- Tag only technologies and capabilities the repository actually has: no topic for a language with no code in it, no `ai-*` without AI access, no `cli` without a command-line entry point.
- Set them when the repository is created and never leave them empty; re-verify after a rename, a repositioning, or a new language or access method. Check with `gh repo view --json repositoryTopics`; up to 20 is fine.

## Related Files

- Naming compliance is hard rule H1: see [Hard Rules](./hard-rules.md)
- Metadata review is dimension D10: see [Review Dimension Matrix](./review-dimension-matrix.md)
- The resulting document is `docs/naming.md`: see [Document Matrix](./document-matrix.md)

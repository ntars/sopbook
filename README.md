# sopbook (Engineering SOP Handbook)

**English** | [简体中文](./README.zh-CN.md)

**A stack-agnostic engineering SOP handbook: 68 SOPs covering the entire project lifecycle — initiation, requirements, architecture, development, testing, deployment, operations, iteration — classified for on-demand reference, in Chinese and English editions. Ships with four zero-dependency programmatic adapters: CLI, MCP server, Skill, and Expert package. It is a handbook to adapt, not a single standard — every team may keep, change or drop what does not fit.**

> **Repository Description**
>
> `An engineering SOP handbook: 68 lifecycle SOPs in Chinese and English, with a zero-dependency CLI, MCP server and Skill. | 工程 SOP 手册：68 篇 SOP 讲清「项目如何做完」，中英双语，附零依赖 CLI、MCP 服务器与 Skill。`
>
> **Topics** (20, English only)
>
> `ai-agents`、`ai-coding`、`cli`、`code-review`、`documentation`、`engineering-standards`、`github`、`markdown`、`mcp`、`mcp-server`、`multilingual`、`open-source`、`project-management`、`python`、`readme`、`sdlc`、`software-development`、`sop`、`specification`、`templates`

![CI](https://github.com/ntars/sopbook/actions/workflows/ci.yml/badge.svg)
![Status](https://img.shields.io/badge/status-Chinese%20and%20English%20delivered-brightgreen?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)

> **Current status (must read)**: version fixed at `1.0.0` (continuously maintained handbook — no releases, no tags; changes are logged by date).
>
> | Item | Measured value |
> |---|---|
> | Language editions | **2** (Simplified Chinese, English), each with 68 specifications + 1 index page = 69 `.md` files |
> | Total specification documents | **138** `.md` files (2 × 69), **15563** lines |
> | Code | `cli/` + `mcp/` = **2128** lines of Python, **zero third-party dependencies** |
> | Structural check | `check --lang all --include-root` → **145 documents / 0 issues** (138 specs + 7 root docs) |
> | Index coverage | `filenames` → **0 issues** |
> | Tests | `cli` 35 + `mcp` 10 = **45 tests pass** |
> | Cross-language consistency | `xcheck` → **69 items / 0 issues** |
> | Glossary matrix | `termcheck` → **0 issues** |
> | Auto-fix backlog | `optimize` → **planned fixes 0** |
> | CI | 4 Python versions (3.8 / 3.10 / 3.12 / 3.13) all green |
>
> **This repository is the first implementation case of its own specification set**: this README and every document under `locales/`, `cli/`, `mcp/`, `skill/`, and `expert/` are written according to this specification set and pass its structural checks.

---

## 1. Project Name and Positioning

**What it is**: a set of **written specifications about "how to finish a project"**. It is not a framework, not a set of code templates, and not a code linter. It cuts the software project lifecycle into 68 independently consultable specification entries; each entry states what this stage must produce, which fields are required, and what getting it wrong typically looks like.

| Dimension | Positioning |
|---|---|
| **Subject** | The engineering process itself: initiation, requirements, architecture, development, testing, deployment, operations, iteration |
| **Form** | 68 standalone Markdown files, navigable via seven domains, consumed on demand, no linear reading required |
| **Tech stack** | **Irrelevant**. Assumes no language, framework, or deployment model |
| **Does not produce** | No code generation, no substitute for team decisions, no legal advice |
| **Extras** | Zero-dependency CLI + MCP server + Skill + Expert package — four programmatic adapters |

**One-line positioning**: a specification set you can hand to a team as its working handbook — and it is itself a compliant sample of that same specification set.

**Current version**: `1.0.0` (fixed, no releases; changes logged by date in [`CHANGELOG.md`](./CHANGELOG.md)) ｜ **Maintenance**: active, Chinese and English delivered ｜ **Default branch**: `main` ｜ **License**: MIT

### 1.1 About the name

`sopbook` = SOP (Standard Operating Procedure) + book: a working handbook.

It is called SOP rather than "standard" on purpose: every team works differently. What is collected here is a handbook to consult and adapt, not the one right answer; teams keep, change or drop what does not fit their size, stack and process.

The same word is the shared prefix of the CLI entry (`cli/sopbook.py`), the MCP server (`sopbook-mcp`), the Skill (`sopbook-optimize`) and the expert package (`sopbook-docs-optimizer`).

### 1.2 Language editions

| Language | Code | Status | Entry |
|---|---|---|---|
| Simplified Chinese | zh-CN | Complete (69 files, master) | [Open](./locales/zh-CN/README.md) |
| English | en-US | Complete (69 files) | [Open](./locales/en-US/README.md) |

Adding a language only requires creating a directory and translating per the same specifications, **without changing any existing language's files** — which is precisely the precondition for `xcheck` to compare Chinese and English by structural fingerprint.

---

## 2. Project Introduction

### 2.1 Background

A project rarely fails to finish because the code cannot be written. More often the failure lives in the process:

- Nobody wrote down what is **out of scope** at initiation, so scope drifts midway
- The README has three paragraphs of technical highlights but not one line about how to install or run it
- Commit messages read `update` and `fix bug`; three months later nobody knows what changed
- LICENSE and THIRD-PARTY.md are missing or contradict each other, so open-source compliance review blocks the release
- When an incident happens there is no rollback procedure, so decisions are improvised

These share a trait: **none is a technical problem — each is a "do we have a written specification" problem.** The usual answer is "go read some large company's open-source standard" — a document aimed at a specific organisation, stack, and scale, which does not transplant cleanly.

### 2.2 Problems addressed

| Problem | Common state | What this specification set does |
|---|---|---|
| Specifications scattered | Partly in a wiki, partly in someone's notes | 68 standalone files with unified naming, structure, and index |
| Specifications too long to read | A several-hundred-page manual | One file, one responsibility; consult on demand; typically under 100 lines each |
| Specifications coupled to a stack | "When using Maven, do this" | Stack-agnostic; talks only about process and artifacts |
| Specifications unreadable by programs | Natural-language prose only | Stable file names + language-code paths + a machine-readable metadata specification |
| Specifications that violate themselves | Writing rules without following them | **This repository passes all its own structural checks** (0 issues) |

### 2.3 How it differs from similar things

| Not this | Difference |
|---|---|
| Not an awesome-list | Every entry has field definitions, filling instructions, and complete examples — not a link list |
| Not a scaffold / template repository | Only nine copy-ready templates; the bulk is specification text |
| Not a linter | The CLI checks **document structure** (broken links, orphans, code fences, index counts), not code style |
| Not a compliance certification | References open-source compliance requirements but constitutes no legal advice |

---

## 3. Core Features

### 3.1 The specification set itself

| Domain | Documents | Coverage |
|---|---|---|
| 1. Governance | 10 | Lifecycle mapping, specification selection guide, roles and responsibilities, execution process, hard rules, prohibited practices, glossary, contribution guide, code of conduct, disclaimer |
| 2. Planning | 3 | Project initiation and requirements, roadmap, information collection and templates |
| 3. Naming and documentation | 21 | Project naming, document matrix, seven README documents (sections / template / research / visual layout / badges / category adaptation / metadata), writing standards, multilingual, feature writing, changelog, API documentation, Issue and PR templates, plus four copy-ready templates |
| 4. Development and engineering | 12 | Code style, Git workflow, commit messages, code review, testing, dependency management, architecture design, API design, database design, CI workflow, code ownership, accessibility |
| 5. Quality and compliance | 9 | Review dimensions, quality gates, quality metrics, open-source compliance, THIRD-PARTY.md, LICENSE, security and privacy, audit report format, requirements traceability matrix |
| 6. Release and operations | 10 | Push and release, version management, deployment and rollback, observability, incident response, open-source promotion, migration guide, troubleshooting, iteration retrospective, legacy project alignment checklist |
| 7. AI and machine adaptation | 4 | Machine-readable metadata, Skill authoring, MCP tools, agent invocation and prompts |
| **Total** | **68** (plus the `README.md` index page = 69 files) | |

### 3.2 Four programmatic adapters

| Adapter | Location | Capability |
|---|---|---|
| **CLI** | [`cli/sopbook.py`](./cli/sopbook.py) | Nine subcommands: `check` / `optimize` / `list` / `spec` / `status` / `xcheck` / `termcheck` / `filenames` / `package` |
| **MCP server** | [`mcp/server.py`](./mcp/server.py) | stdio JSON-RPC 2.0, seven tools, registers with any MCP client |
| **WorkBuddy Skill** | [`skill/SKILL.md`](./skill/SKILL.md) | One-click document specification optimisation, packaged as [`dist/sopbook-optimize.zip`](./dist/sopbook-optimize.zip) |
| **WorkBuddy Expert package** | [`expert/`](./expert/) | Conversational checking and fixing, with avatar and quick prompts |

### 3.3 Copy-ready templates (9)

| Template | Purpose | Companion specification |
|---|---|---|
| [README standard template](./locales/en-US/readme-standard-template.md) | Project front page covering 20 sections | README sections specification |
| [Disclaimer template](./locales/en-US/disclaimer-template.md) | Responsibility boundaries and warranty disclaimer | Disclaimer |
| [Contribution guide template](./locales/en-US/contribution-guide-template.md) | Participation process for external contributors | Contribution guide specification |
| [Code of conduct template](./locales/en-US/code-of-conduct-template.md) | Community conduct rules and enforcement | Code of conduct specification |
| [SECURITY template](./locales/en-US/security-template.md) | Vulnerability reporting channels and response timelines | Security and privacy specification |
| [Information collection and templates](./locales/en-US/information-collection-and-templates.md) | One-time field collection before initiation | Project initiation and requirements specification |
| [Audit report format](./locales/en-US/audit-report-format.md) | Per-dimension evidence and release decision before push | Quality gates |
| [Migration guide specification](./locales/en-US/migration-guide-specification.md) | Per-version migration steps for breaking changes | Changelog specification |
| [Issue and PR template specification](./locales/en-US/issue-and-pr-template-specification.md) | Structured Issue forms and PR checklists | Contribution guide specification |

---

## 4. Key Features

### 4.1 One file, one responsibility

**Value**: read the one document you need instead of paging through three hundred for a single sentence.

**How**: under `locales/<lang>/`, each `.md` file corresponds to exactly one specification and the file name is the specification name (e.g. `commit-message-specification.md`). Each file opens with a `>`-quoted "what problem this file solves" block declaring its single responsibility, and ends with a "Related Files" section listing upstream and downstream documents. The `check` subcommand verifies both are present.

**Differentiation**: compared with the *Google Engineering Practices* documentation (single long page navigated by anchors) and various "developer handbooks" (organised linearly by chapter, requiring sequential reading). This repository cuts granularity to "one specification = one file". The cost is file count (68 × 2 = 136); the gain is that any single item can be referenced, translated, and verified in isolation.

**Evidence**: `python3 cli/sopbook.py check --path . --lang all` → `documents: 138, issues: 0`.

### 4.2 Machine-verifiable structure, CI-blocking

**Value**: whether the specification set rots is not a matter of human vigilance — CI decides.

**How**: `cli/checkers.py` runs six check classes per language directory — broken links (local `.md` links pointing at missing files), orphans (a non-`README.md` file with no inbound link), missing responsibility statements, unbalanced code fences, index count mismatches, and unregistered placeholders; `--include-root` additionally checks root-level `.md` files for broken links and unclosed fences. `.github/workflows/ci.yml` runs all checks on four Python versions and blocks merges on any failure.

**Differentiation**: most documentation repositories only run `markdownlint` (whitespace, heading levels, type-setting). They do not check **semantic structure** — is this file referenced anywhere? Does the count in the index match reality? This repository's checker is hand-written, standard-library only, and each check maps directly to one of "the six ways a specification set rots".

**Evidence**: `cli/checkers.py` is 323 lines; all four Python matrix jobs (3.8 / 3.10 / 3.12 / 3.13) pass.

### 4.3 Cross-language structural consistency

**Value**: the Chinese and English editions cannot silently deform through translation — a missing section, an extra code block, a mismatched number.

**How**: `cli/sopbook.py xcheck --reference zh-CN` uses Simplified Chinese as the baseline and extracts per-file **structural metrics** — chapter numbering form (`## 一、` and `## 1.` normalised first), heading count, code-fence count, table count, placeholder and number sets — then compares every translated edition document by document.

**Differentiation**: the usual approach in translation projects is "trust the translator to preserve structure", or to `diff` against the source (meaningless, because prose in different languages necessarily differs entirely). This repository compares a **structural fingerprint**, not text — which is what makes automated verification feasible across both editions.

**Evidence**: `python3 cli/sopbook.py xcheck --path . --reference zh-CN --lang all` → `items checked: 69, issues: 0`.

### 4.4 Self-consistent glossary matrix

**Value**: one concept never acquires two translations across Chinese and English, and the prose never uses a term that contradicts the matrix.

**How**: `cli/termcheck.py` verifies that six cross-language reserved terms (`SemVer`, `ADR`, `CoC`, `CI/CD`, `MCP`, `TBD`) appear in prose as rendered in the glossary matrix, and that languages with a registered stem in `TERM_STEMS` keep it consistent (neither Chinese nor English inflects, so the table is empty today; the mechanism stays for future editions).

**Differentiation**: the common practice is to maintain a glossary that nobody verifies is followed. This repository turns the glossary into an **assertion**: whatever the matrix says must appear in the prose.

**Evidence**: `python3 cli/sopbook.py termcheck --path . --lang all` → `issues: 0`.

### 4.5 Zero third-party dependencies

**Value**: CI installs nothing, there is no supply-chain risk, and everything runs from Python 3.8 through 3.13.

**How**: `cli/` and `mcp/server.py` use only the standard library (`argparse`, `json`, `os`, `re`, `shutil`, `sys`, `pathlib`). The MCP server implements stdio JSON-RPC 2.0 by hand with no official SDK. CI contains no `pip install` step — only a one-liner `python -c "import argparse, json, os, re, shutil, sys, pathlib"` to confirm the standard library is available.

**Differentiation**: the vast majority of MCP servers depend on `@modelcontextprotocol/sdk` (Node) or `mcp` (Python), bringing a dependency tree and version conflicts. This server is 400 lines with the protocol hand-written, which buys "clone and run".

**Evidence**: `find cli mcp -name "*.py" | xargs wc -l` → 2128 lines; no pip install step in CI.

### 4.6 Security boundary: path traversal interception

**Value**: MCP tools accept a file-name argument and must have a boundary; otherwise `../../etc/passwd` reads an arbitrary file.

**How**: `get_spec()` in `mcp/server.py` resolves symlinks with `os.path.realpath()` first, then prefix-compares against the allowed language directory's real path; an illegal file name returns "illegal file name" instead of file content. CI contains a dedicated path-traversal test asserting the output contains no `root:` and does contain a rejection message.

**Differentiation**: many local MCP servers treat "the parameter is a file name" as trusted input. This repository treats it as untrusted and keeps verifying that in CI.

**Evidence**: the "path traversal must be rejected" step in `.github/workflows/ci.yml`; recorded as `P0-#3` in [`CHANGELOG.md`](./CHANGELOG.md).

---

## 5. Design Details and Engineering Trade-offs

### 5.1 Why separate files instead of one long document

**Scenario**: 68 specifications would be several thousand lines if merged into one document.

**Approach**: one file per responsibility, flat under `locales/<lang>/`.

**Reason**: the problem with a long document is not its length but **unstable referencing** — anchors like `#section-12` break whenever chapters move, while file names do not. Programmatic adapters (MCP `get_spec`) need a stable identifier, and the file name is exactly that. The cost is 138 files, but that kind of growth is no burden to git or the filesystem.

### 5.2 Why translations keep the file structure but change the file-name stem

**Scenario**: what should `提交信息规范.md` be called once translated into English?

**Approach**: the Chinese edition keeps Chinese file names (`提交信息规范.md`), the English edition uses English file names (`commit-message-specification.md`), but **the order of appearance in the index page must correspond one-to-one**.

**Reason**: localised file names exist because a Chinese file name means nothing to an English reader. Order must correspond because `xcheck` builds the cross-language mapping from the link order in the index page.

### 5.3 Why the baseline language is Simplified Chinese, not English

**Scenario**: `xcheck --reference zh-CN` hard-codes Chinese as the baseline.

**Approach**: it can be pointed at any language, but the only maintained and default baseline is `zh-CN`.

**Reason**: the Chinese edition is the **master** — every entry is written in Chinese first and then translated. Setting the baseline to English would make "the English edition is missing a section" indistinguishable from "the Chinese edition has an extra section". **The baseline should be the edition written first, not the most international one.**

### 5.4 Why `has_related` uses structural detection instead of literal matching

**Scenario**: this check originally matched two strings only: `相关文件` and `Related files`.

**Approach**: replaced with a **structural test** — "there is a local `.md` link after the last level-2 heading" — plus root-word fallbacks for "file / document" in both languages.

**Reason**: the old implementation produced 759 false positives. The English heading is `## Related Files` (capital F), which does not match lowercase `files`; the other ten languages use `相關檔案`, `関連ファイル`, `관련 파일`, `Fichiers associés`, and so on — none matched. **CI had been red since 2026-11-29, and the problem was not in the documents but in the checker itself.** The lesson: any check that adjudicates natural language by literal matching is, in effect, treating translation as a source of bugs. The fix ships with six regression tests (`cli/test_core.py::TestHasRelated`).

### 5.5 Why the MCP server hand-writes the protocol instead of importing an SDK

**Scenario**: an official `mcp` Python package exists and would save the protocol work.

**Approach**: hand-written stdio JSON-RPC 2.0, 400 lines.

**Reason**: MCP's stdio transport is essentially "read a JSON line, write a JSON line", and the protocol surface is narrow (`initialize` / `tools/list` / `tools/call` / error codes). Importing the SDK brings a dependency tree, version compatibility problems, and possibly a downgraded dependency on Python 3.8. 400 hand-written lines buy "any Python 3.8+ can run `python3 mcp/server.py` directly", which is the better trade for the "clone and use" goal.

### 5.6 Why the CI matrix includes end-of-life Python 3.8

**Scenario**: Python 3.8 reached end of life in October 2024.

**Approach**: keep 3.8 and explicitly pin `ubuntu-24.04` (because `ubuntu-latest` has rolled to 26.04, where 3.8 cannot be installed).

**Reason**: the README declares **3.8 as the minimum supported version**. If CI does not run 3.8, that declaration is just words — the moment a commit uses 3.9 syntax (e.g. `dict | dict`), the declaration becomes false and nobody notices. **If you declare a minimum version, you must run on the minimum version.**

### 5.7 Why check IDs (`P0-#3`, `P1-#15`) appear in commit messages and code comments

**Scenario**: `CHANGELOG.md` and `ci.yml` contain identifiers like `P3-#18` and `P0-#3`.

**Approach**: keep the IDs and map each to a concrete change in `CHANGELOG.md`.

**Reason**: these IDs come from a systematic self-audit (a problem list grouped by priority P0–P3). Keeping them makes "why does this test exist" traceable — the "optimize --json validity" check in `ci.yml` is tagged `P3-#18`, so anyone tempted to delete it can see it corresponds to a check that was once missing. **A test's value is not only in its assertion but in why it was written.**

### 5.8 Why `THIRD-PARTY.md` exists even with zero third-party dependencies

**Scenario**: there are no third-party runtime dependencies, so by the usual logic no THIRD-PARTY.md is needed.

**Approach**: ship a complete `THIRD-PARTY.md` anyway, with seven parts (project statement, third-party inventory, asset sources, disclaimer, modification statement, items to confirm).

**Reason**: this is the requirement of section 1 of this repository's own [`third-party-specification.md`](./locales/en-US/third-party-specification.md) — "THIRD-PARTY.md must be a standalone file and must not be merged into the README". **A specification set that does not follow its own specifications is the most fatal failure mode**: readers discover that what you say and what you do are not the same thing, and the credibility of the whole set drops to zero.

### 5.9 Why `dist/` contains a zip

**Scenario**: `skill/` already holds readable source files, so why also `dist/sopbook-optimize.zip`?

**Approach**: keep the zip (2 files, about 7 KB) containing `SKILL.md` + `references/optimization-rules.md`, built deterministically by `python3 cli/sopbook.py package --path .` (fixed timestamps and order; rebuilding yields identical bytes).

**Reason**: the distribution form of a WorkBuddy Skill is a zip that users download and import, not a repository clone. Keeping source and package side by side means that after editing `skill/SKILL.md` you rerun the `package` subcommand — no longer a manual step.

### 5.10 Why `optimize`'s auto-fix scope is deliberately conservative

**Scenario**: what can `optimize --fix` repair automatically?

**Approach**: only **structurally safe problems with no semantic ambiguity** — tagging bare code fences with `text`. Broken links, responsibility statements, index counts, placeholders and other issues are reported only, never rewritten automatically; humans fix them against the specification.

**Reason**: semantic correctness of prose cannot be judged automatically. A conservative auto-fixer's worst outcome is "did not fix it"; an aggressive auto-fixer's worst outcome is "broke it while you believed it was fixed". CI contains a dedicated "fix preview must be empty" check that reverse-validates `check` for under-reporting.

### 5.11 Why this README also uses the 20-section structure

**Scenario**: must the specification set's own README obey its [README sections specification](./locales/en-US/readme-sections-specification.md)?

**Approach**: yes. This document is the 20-section structure, plus a final "Related Files" section as the specification requires.

**Reason**: this is the same principle as §5.8 — **the only persuasive force comes from being compliant yourself**. The most common mistake a specification set makes is "written beautifully, but does not comply with itself". This repository's CI checks the structure of every `locales/<lang>/*.md` (responsibility statement, related files, fences, index counts) and additionally checks root-level `.md` files for broken links and unclosed fences via `check --include-root`.

---

## 6. Tech Stack and Dependency List

### 6.1 Tech stack

| Layer | Technology | Notes |
|---|---|---|
| Documents | **Plain Markdown** | No static site generator, no custom syntax extensions |
| CLI | **Python 3.8+**, standard library | `argparse` / `json` / `os` / `re` / `shutil` / `sys` / `pathlib` |
| MCP server | **Python 3.8+**, standard library | Hand-written stdio JSON-RPC 2.0, no SDK |
| Tests | **unittest** | Standard library, `cli/test_core.py` + `mcp/test_server.py` |
| CI | **GitHub Actions** | 4-version Python matrix |

### 6.2 Dependency list

| Category | Dependency | Notes |
|---|---|---|
| Third-party runtime dependencies | **None** | No `requirements.txt`, no `package.json`, no `pyproject.toml` anywhere |
| Python standard library | `argparse`, `json`, `os`, `re`, `shutil`, `sys`, `pathlib` | All CLI and MCP logic |
| CI Actions | `actions/checkout@v4`, `actions/setup-python@v5` | Official Actions, MIT, not vendored into the repository |

### 6.3 External services (badges only, not required for use)

| Service | Purpose | Required |
|---|---|---|
| GitHub Actions | CI badge | No |
| shields.io | Status and license badges | No |

**All three badges are external image links; the repository is fully usable offline after cloning.**

### 6.4 Version support matrix (measured in CI)

| Python | Status |
|---|---|
| 3.8 | ✅ Pass (`ubuntu-24.04`) |
| 3.10 | ✅ Pass (`ubuntu-24.04`) |
| 3.12 | ✅ Pass (`ubuntu-24.04`) |
| 3.13 | ✅ Pass (`ubuntu-latest`) |

---

## 7. Installation and Deployment

### 7.1 Prerequisites

- **Python 3.8+** (standard library only, no pip install)
- **Git** (not required if you only read the specification text)
- No Node, no Docker, no database

### 7.2 Install

```bash
git clone https://github.com/ntars/sopbook.git
cd sopbook
```

**There is no installation step.** Nothing to install, nothing to compile, nothing to initialise.

### 7.3 Verify the installation

```bash
# Structural check (Chinese and English, 138 documents)
python3 cli/sopbook.py check --path . --lang all

# Unit tests
python3 -m unittest cli.test_core -v
python3 -m unittest discover -s mcp -p 'test_*.py' -v
```

Expected: `documents: 138, issues: 0`; `Ran 23 tests ... OK`; `Ran 10 tests ... OK`.

### 7.4 Deploy (as a CI gate in your own repository)

Copy `cli/` into your repository, or check out this repository in CI and invoke it:

```yaml
- name: Documentation structure check
  run: python3 path/to/cli/sopbook.py check --path . --lang all
```

**Note**: `--path` points at **your own repository root**, where it looks for `locales/<lang>/`. If your repository is single-language with no `locales/`, either drop `--lang all` for a concrete language code, or create the directories per the [multilingual specification](./locales/en-US/multilingual-specification.md).

### 7.5 Register as an MCP server

Write into your MCP client's `mcpServers`:

```json
{
  "sopbook": {
    "command": "python3",
    "args": ["/absolute/path/sopbook/mcp/server.py"]
  }
}
```

**Note**: the path must be **absolute**; the server communicates over stdio, so do not add a `--port` style argument.

### 7.6 Install as a WorkBuddy Skill

Download [`dist/sopbook-optimize.zip`](./dist/sopbook-optimize.zip) and import it into WorkBuddy (Skill management → import zip).

---

## 8. Quick Start

### 8.1 Look up a single specification

```bash
ls locales/en-US/                                   # 68 specifications + README index
python3 cli/sopbook.py list --lang en-US --path .   # list all file names
python3 cli/sopbook.py spec --lang en-US --path . --name commit-message-specification.md
```

### 8.2 Start a project from zero

1. Read the [specification selection guide](./locales/en-US/specification-selection-guide.md) and pick a combination by project type and team size. Minimal usable = 10 documents, standard public = 26 documents, full compliance = 68 documents.
2. Use the [lifecycle mapping table](./locales/en-US/lifecycle-mapping-table.md) to locate the specifications for the current stage. Stages have no mandatory ordering, but **exit gates cannot be skipped**.
3. Copy the [README standard template](./locales/en-US/readme-standard-template.md) and replace `{{PLACEHOLDERS}}` section by section.
4. Before pushing, walk the self-check in the [push and release specification](./locales/en-US/push-and-release-specification.md).

### 8.3 Health-check an existing project

```bash
# Structural issues (broken links, orphans, fences, index, placeholders)
python3 cli/sopbook.py check --path . --lang all --json

# Cross-language structural consistency
python3 cli/sopbook.py xcheck --path . --reference zh-CN

# Glossary matrix
python3 cli/sopbook.py termcheck --path .

# Auto-fix preview (no --fix means preview only)
python3 cli/sopbook.py optimize --path . --lang all

# Apply after confirming (with backups)
python3 cli/sopbook.py optimize --path . --lang all --fix --backup
```

**`optimize` without `--fix` is a read-only preview** and safe to run. Adding `--backup` writes `.bak` files alongside the originals.

### 8.4 Add a language

```bash
mkdir locales/xx-XX
# Translate the 69 files from locales/en-US/ (or zh-CN/), naming files in that language
# The link order in the index page README.md must correspond one-to-one with the baseline
python3 cli/sopbook.py xcheck --path . --reference zh-CN
```

**Key point**: `xcheck` builds the cross-language mapping from the index page's link order. A wrong order is reported as "structural inconsistency", not as "missing translation".

### 8.5 Exit codes

| Exit code | Meaning |
|---|---|
| `0` | OK |
| `64` | Usage error (bad arguments) |
| `65` | Issues found |

CI uses `65` to block merges. In scripts, do not test for "non-zero" only — `64` is a configuration error needing a human, `65` is a documentation issue that can be auto-fixed.

---

## 9. Configuration

### 9.1 No configuration file

This repository **has no configuration file**. The language list is discovered from directories under `locales/` (`get_supported_langs()` in `cli/config.py`), and the glossary matrix is hard-coded as `TERM_MATRIX_TERMS` in `cli/config.py`.

### 9.2 CLI arguments

| Argument | Applies to | Notes |
|---|---|---|
| `--path` | All | Repository root, defaults to the current directory |
| `--lang` | `check` / `optimize` / `list` / `spec` / `xcheck` / `termcheck` | A language code, or `all` |
| `--reference` | `xcheck` | Baseline language, defaults to `zh-CN` |
| `--name` | `spec` | Specification file name (with `.md`) |
| `--json` | All | Emit structured JSON instead of human-readable text |
| `--fix` | `optimize` | Actually apply fixes (omit for preview) |
| `--backup` | `optimize` | Write `.bak` backups before fixing |

### 9.3 Glossary matrix (`cli/config.py`)

```python
TERM_MATRIX_TERMS = ["SemVer", "ADR", "CoC", "CI/CD", "MCP", "TBD"]
```

These six terms **stay in their original form in every language** and are never translated. `termcheck` verifies how they appear in prose against the matrix.

**Why these six**: they are cross-language industry abbreviations whose translations become unsearchable. If `ADR` (Architecture Decision Record) is rendered as "architecture decision record" in prose, an English reader searching `ADR` finds nothing.

### 9.4 Exit codes

See §8.5. Defined in `cli/sopbook.py`: `EXIT_OK = 0`, `EXIT_USAGE = 64`, `EXIT_ISSUES = 65`.

### 9.5 CI environment variables

**No custom environment variables.** CI depends only on `GITHUB_TOKEN` (injected by Actions, permission `contents: read`).

---

## 10. API and Module Reference

### 10.1 CLI subcommands

| Subcommand | Purpose | Key implementation |
|---|---|---|
| `check` | Six structural check classes (broken links, orphans, responsibility statements, fences, index counts, placeholders); `--include-root` adds root-level `.md` checks | `checkers.check_language` + `checkers.check_root_docs` |
| `optimize` | Safe auto-fix; preview only without `--fix` | `optimize.optimize` |
| `list` | List all specification files in a language directory | `optimize.list_specs` |
| `spec` | Print one specification in full | `optimize.get_spec` |
| `status` | Completion status per language | `optimize.language_status` |
| `xcheck` | Cross-language structural consistency | `checkers.cross_check_language` |
| `termcheck` | Glossary matrix self-consistency | `termcheck.term_check_language` |
| `filenames` | Index coverage consistency per language (file names may be localised) | `checkers.check_filename_consistency` |
| `package` | Build the Skill package `dist/sopbook-optimize.zip` | `packaging.build_skill_package` |

### 10.2 MCP tools (7)

| Tool name | Maps to CLI | Arguments |
|---|---|---|
| `sopbook_check` | `check` | `lang` (default `all`), `path` |
| `sopbook_optimize` | `optimize` | `lang`, `path`, `fix`, `backup` |
| `sopbook_list_specs` | `list` | `lang`, `path` |
| `sopbook_get_spec` | `spec` | `lang`, `name`, `path` |
| `sopbook_language_status` | `status` | `path` |
| `sopbook_xcheck` | `xcheck` | `reference`, `lang`, `path` |
| `sopbook_termcheck` | `termcheck` | `lang`, `path` |

**Protocol**: stdio JSON-RPC 2.0 supporting `initialize`, `tools/list`, `tools/call`. An invalid message returns `-32600` instead of throwing and exiting.

### 10.3 Core modules (`cli/`)

| Module | Lines | Responsibility |
|---|---|---|
| `checkers.py` | 323 | `check_language` / `check_root_docs` / `cross_check_language` / `check_filename_consistency` / `index_links` |
| `sopbook.py` | 252 | Command-line entry, argparse subcommand dispatch, exit codes |
| `optimize.py` | 205 | Fix logic, report output, `get_spec` / `list_specs` / `language_status` |
| `packaging.py` | 55 | `build_skill_package`: deterministic Skill zip builder |
| `parsing.py` | 174 | `strip_code` / `analyze_fences` / `local_md_links` / `has_purpose` / `has_related` |
| `termcheck.py` | 134 | Glossary matrix verification |
| `config.py` | 56 | `TERM_MATRIX_TERMS` / `get_supported_langs` |

### 10.4 Core parsing functions (`cli/parsing.py`, shared by CLI and MCP)

| Function | Purpose |
|---|---|
| `strip_code(text)` | Remove fenced code blocks and inline code, leaving only scannable prose |
| `analyze_fences(text)` | Return `{"bare_open": [...], "unclosed": [...]}` to detect fence pairing |
| `local_md_links(text)` | Extract local `.md` link targets, filtering external links and anchors |
| `has_purpose(text)` | Detect a responsibility statement block (a `>`-quoted paragraph before the first level-2 heading) |
| `has_related(text)` | Detect a trailing "Related Files" section (structural, language-agnostic) |

### 10.5 MCP server (`mcp/server.py`, 400 lines)

| Component | Notes |
|---|---|
| Transport | stdio; read a JSON line, write a JSON line |
| Methods | `initialize` / `tools/list` / `tools/call` |
| Security | `get_spec()` resolves symlinks with `os.path.realpath()` before prefix comparison, intercepting `../` traversal |
| Errors | Non-object message → `-32600`; unknown method → `-32601`; unknown tool → error response; the process never exits |

---

## 11. Directory Structure

```
sopbook/
├── README.md                    # English entry (this document)
├── README.zh-CN.md              # Simplified Chinese entry (master edition)
├── CHANGELOG.md                 # Date-based change log (no version numbers, 47 lines)
├── LICENSE                      # MIT
├── THIRD-PARTY.md               # Third-party statement and asset sources
│
├── locales/                     # 2 languages × 69 .md = 138 files
│   ├── zh-CN/                   # Simplified Chinese (master, xcheck baseline)
│   │   ├── README.md            #   index page, 69 links
│   │   ├── 硬规则.md             #   the following are the 68 specifications
│   │   ├── 提交信息规范.md
│   │   ├── README标准模板.md
│   │   ├── 免责声明.md
│   │   └── …（69 in total）
│   └── en-US/                   # English (see en-US/README.md for the full list)
│
├── cli/                         # Command-line tool, 1558 lines (incl. tests), zero dependencies
│   ├── sopbook.py               #   252  entry and subcommand dispatch
│   ├── checkers.py              #   323  check / xcheck / filenames / root docs
│   ├── optimize.py              #   205  optimize / spec / list / status
│   ├── packaging.py             #    55  deterministic Skill packaging
│   ├── parsing.py               #   174  fences, links, responsibility, related files
│   ├── termcheck.py             #   134  glossary matrix
│   ├── config.py                #    56  glossary and language discovery
│   ├── test_core.py             #   179  23 unit tests
│   ├── test_plugin.py           #    53  3 plugin tests
│   └── test_tools.py            #   127  9 tool tests
│
├── mcp/                         # MCP server, 570 lines (incl. tests), zero dependencies
│   ├── server.py                #   400  stdio JSON-RPC 2.0, 7 tools
│   └── test_server.py           #   170  10 unit tests
│
├── skill/                       # WorkBuddy Skill source
│   ├── SKILL.md                 #   193
│   └── references/
│       └── optimization-rules.md  # 106
│
├── expert/                      # WorkBuddy Expert package
│   ├── README.md                #    47
│   ├── agents/sopbook-docs-optimizer.md   # 46
│   ├── avatars/expert.png
│   └── .codebuddy-plugin/plugin.json
│
├── dist/                        # Skill package artifact (built by the package subcommand)
│   └── sopbook-optimize.zip     #    about 7 KB, 2 files
│
└── .github/workflows/
    └── ci.yml                   # 4-version matrix + MCP smoke test
```

### 11.1 Count verification

| Item | Count |
|---|---|
| Tracked files (git) | **168** |
| Specification documents (`locales/**/*.md`) | **138** (2 × 69) |
| Files per language | **69** (68 specifications + 1 index page) |
| Python code | **2128** lines (`cli` 1558 + `mcp` 570), of which tests are **529** lines (`test_core` 179 + `test_plugin` 53 + `test_tools` 127 + `test_server` 170) |
| Document lines | **15563** lines |

---

## 12. Performance

### 12.1 Check timings (measured, Apple M5 Max)

| Command | Scale | Time |
|---|---|---|
| `check --lang zh-CN` | 69 documents | < 0.2 s |
| `check --lang all` | 138 documents | < 1 s |
| `xcheck --reference zh-CN` | 69 items × 1 other language compared | < 1 s |
| `termcheck --lang all` | 2 languages × 6 terms | < 0.5 s |
| `optimize --lang all` (preview) | 138 documents | < 1 s |
| `unittest discover -s cli` | 35 tests | < 0.1 s |
| `unittest mcp.test_server` | 10 tests | 0.10 s |

**All gates finish within 3 seconds**, so they can be used as a pre-commit hook.

### 12.2 CI timings

| Job | Time |
|---|---|
| `spec-check` (single Python version) | ~25–30 s |
| `mcp-smoke` | ~15 s |
| **Full pipeline (4 versions in parallel)** | **~30 s** |

### 12.3 Scale limits

| Dimension | Current | Observed bottleneck |
|---|---|---|
| Languages | 2 | None. Adding a language adds a directory, not code |
| Files per language | 69 | None |
| Total documents | 138 | Linear scan; `check --lang all` still under 1 s |
| Single file size | Mostly < 15 KB | No special handling |

### 12.4 No benchmark comparison

**There is no throughput comparison against other documentation checkers.** Reason: `markdownlint`, `vale`, and similar tools check **typesetting and style**, while this repository checks **cross-file structural consistency** (orphans, index counts, cross-language mapping). Different tasks; a comparison would be meaningless.

---

## 13. Security and Privacy

### 13.1 Data

| Item | Status |
|---|---|
| User data collection | **None** |
| Telemetry / reporting | **None** |
| Network requests | **None**. CLI and MCP server run fully offline; `grep -rn "urllib\|requests\|socket\|http" cli mcp` returns nothing |
| Read scope | Only `locales/**/*.md` under the `--path` directory |
| Write scope | Only files inside `locales/`, only with `optimize --fix`, and `--backup` writes `.bak` first |

### 13.2 Path traversal protection

`get_spec(lang, name)` in `mcp/server.py`:

1. Resolves symlinks with `os.path.realpath()` (defeats `symlink → /etc/passwd`)
2. Prefix-compares against the real path of `locales/<lang>/`
3. On mismatch returns "illegal file name" without reading the file

**CI has a dedicated test**: pass `../../etc/passwd`, assert the output contains no `root:` and does contain a rejection message.

### 13.3 Supply chain

| Item | Status |
|---|---|
| Third-party runtime packages | None |
| CI Actions | 2 official Actions (`checkout@v4`, `setup-python@v5`) |
| `pip install` | **Absent from CI** |
| Lock file | Not needed (no dependencies) |

### 13.4 Privacy

Specification text contains no personal information. `expert/avatars/expert.png` is an asset made for this repository. The only personal information is the copyright holder name `ntars` in `LICENSE` and `THIRD-PARTY.md`, which is a required attribution.

### 13.5 Limitations

| Item | Notes |
|---|---|
| No signature verification | Files written by `optimize --fix` carry no checksum; relies on `.bak` and git |
| CI Actions not pinned to SHA | Uses `@v4` / `@v5` tags rather than commit SHAs, so tag rewriting is theoretically possible |
| Term checks are literal | `termcheck` relies on string matching and cannot detect synonym substitution |

---

## 14. Compatibility

### 14.1 Platforms

| Platform | Status |
|---|---|
| macOS (Apple Silicon / Intel) | ✅ Measured |
| Linux x86_64 | ✅ Measured in CI (ubuntu-24.04 / ubuntu-latest) |
| Windows | 🟡 Theoretically works (pure standard library, `pathlib` for paths), not measured |
| Any platform + Python 3.8+ | 🟡 Should work |

### 14.2 Python versions

See §6.4. **Minimum 3.8, verified in CI.**

### 14.3 Document formats

| Format | Support |
|---|---|
| Markdown (CommonMark) | ✅ |
| GFM tables and task lists | ✅ (`xcheck` counts tables) |
| Fenced code blocks (backticks / tildes) | ✅ Both recognised |
| MDX / custom syntax extensions | ❌ Not supported; interferes with fence parsing |
| HTML blocks | 🟡 Readable but excluded from structural statistics |

### 14.4 Directory convention (hard requirement)

`check` and `xcheck` assume the following structure:

```
<path>/
└── locales/
    └── <lang-code>/          # e.g. en-US, zh-CN
        ├── README.md         # index page (xcheck builds the mapping from its link order)
        └── *.md              # specification files
```

**Repositories that do not follow this structure cannot use the tools directly.** If your repository is single-language with no `locales/`, first create the directories per the [multilingual specification](./locales/en-US/multilingual-specification.md), even if there is only one language.

### 14.5 Coexistence with other tools

| Tool | Coexistence |
|---|---|
| `markdownlint` | ✅ Complementary; checks typesetting, not structure |
| `vale` / `textlint` | ✅ Complementary; checks style |
| Static site generators (Hugo / VitePress) | ✅ Plain Markdown works as a content source |
| pre-commit | ✅ All checks complete within 3 seconds |

---

## 15. Known Issues and Limitations

### 15.1 Known issues

| # | Issue | Impact | Status |
|---|---|---|---|
| 1 | **`has_related` long produced 759 false positives** | CI had been red since 2026-11-29. Root cause: it matched only the Chinese `相关文件` and the English lowercase `Related files`, while actual headings were `Related Files` / `相關檔案` / `関連ファイル` and so on | ✅ **Fixed** (structural detection), plus 6 regression tests |
| 2 | **`filenames` subcommand output is misleading** | The old implementation treated localised file names as "missing", so the Chinese and English directories each reported 68 missing files | ✅ **Fixed**: now an index coverage check (`index-missing-file` / `index-unlisted-file`) per language; wired into CI |
| 3 | **`dist/` packaging is a manual step** | After editing `skill/SKILL.md` the zip had to be rebuilt by hand | ✅ **Fixed**: new `package` subcommand (fixed timestamps, reproducible), and the shipped zip was rebuilt with it |
| 4 | **Root READMEs are not covered by the self-check** | `check` scanned only `locales/`; root `README.md` / `README.zh-CN.md` were not structurally verified | ✅ **Fixed**: `check --include-root` verifies root-level `.md` files for broken links and unclosed fences; wired into CI |
| 5 | **`CHANGELOG.md` version dates are placeholders** | The old log followed semantic versions and left `[1.1.0] - 2024-XX-XX` as a placeholder date | ✅ **Handled**: the project is now a continuously maintained handbook with version fixed at `1.0.0`, no releases, and changes logged by date |
| 6 | **`THIRD-PARTY.md` was added in a previous round** | The repository previously had no THIRD-PARTY.md, contradicting section 1 of its own `third-party-specification.md` | ✅ **Fixed** |
| 7 | **`optimize --fix` has no idempotency assertion** | CI verified "fix preview is zero" but not "running fix twice changes nothing" | ✅ **Fixed**: CI now asserts the second run reports `planned=0`, `changes=[]` |
| 8 | **Some specifications hard-coded a single way** | Version start, release flow, README section count and topic count each gave one answer, forcing mismatched project shapes into it | ✅ **Fixed (this round)**: versioning mode follows project shape; projects without releases may lock the version and log by date; README sections are trimmable by type; topics are relevance-first with a cap of 20 |

### 15.2 Content limitations

| Item | Notes |
|---|---|
| No executable validation scripts | The specifications are methodology templates; they provide no business-logic checking tools |
| Sample parameters must be replaced | Every project name, version, and path in examples is a placeholder and must be substituted |
| Legal text is reference only | Translations of LICENSE / THIRD-PARTY.md / disclaimer are for reference; the English original prevails |
| No `manifest.json` | The machine-readable manifest is provided as specification and example; generate it from the example for programmatic access |
| Semantic proofreading remains manual | Automated checks cover structure only; wording quality and logical consistency cannot be judged automatically |
| English translation drift | Structural checks pass, but naturalness has not been reviewed by a native speaker line by line |

### 15.3 Unimplemented features

| Feature | Notes |
|---|---|
| `manifest.json` generator | Auto-produce a machine-readable manifest from `locales/` |
| Semantic-level checks | Detect "one concept, two phrasings" |
| Single-language mode | Check flat repositories with no `locales/` structure |
| Incremental checking | Check only files touched by `git diff` (currently full scan, but already fast enough) |

### 15.4 What this project does not do

| Not doing | Reason |
|---|---|
| Code style checking | That is a linter's job; this repository only says "where the team conventions are written down" |
| Automatic translation | Translation quality demands are high; machine translation destroys structural fingerprints |
| Project scaffolding generation | Only nine copy-ready templates; no code generator |
| Compliance certification | References open-source compliance requirements but constitutes no legal advice |
| Static site | Plain Markdown stays readable by any renderer |

---

## 16. Changelog

The full record is in [CHANGELOG.md](./CHANGELOG.md). **This project is a continuously maintained specification handbook; its version is fixed at `1.0.0`, with no releases and no tags.** Changes are recorded by date, not by semantic version number.

### 2026-12-18 (this round)

**Making the rules adaptive**

- The version-management specification introduces a choice of versioning modes: semantic versioning for released projects, calendar versioning for high-frequency online services, and a locked `1.0.0` with no releases for continuously maintained documents / specifications / handbooks; prototype projects may start at `0.x` marked experimental
- Projects without releases are exempt from version bumps, tags, Releases and per-version migration guides; the changelog may use date-sectioned records (clause 10 of the changelog specification)
- The push-and-release specification states that projects without a release plan may skip tags and Release Notes while pre-push checks and branch protection still apply
- The README sections specification now treats the 20 sections as the full standard, trimmable per the README category adaptation guide (omitted sections must state why)
- Topic tags are no longer forced to fill all 20 slots: relevance first, up to 20; the "all lowercase" wording becomes lowercase-English guidance (synced across the naming specification, information collection, review matrix, legacy checklist, README template and README sections, in Chinese and English)

**Tooling completion**

- New `package` subcommand that deterministically rebuilds `dist/sopbook-optimize.zip`
- `check --include-root` checks root-level `.md` files for broken links and unclosed fences
- `filenames` is now an index coverage check and no longer reports localised file names as missing
- CI adds index coverage, root docs and `optimize --fix` idempotency assertions; new `cli/test_tools.py` (9 tests)
- Skill documentation examples aligned with actual JSON output; Skill package rebuilt

**Fixes**

- Version locked to `1.0.0`: `VERSION`, `cli/config.py`, `expert/.codebuddy-plugin/plugin.json` and both root READMEs synced
- Expert README drops the nonexistent registration script and documents the package layout
- Stale line, file and module counts in the root READMEs corrected; duplicated `en-US` tree row removed


---

## 17. Future Roadmap

**All items are non-committal plans, adjusted to actual needs, with no delivery dates and no version numbers (the version is fixed at `1.0.0`; this project does not publish releases).**

| Priority | Item | Acceptance criterion |
|---|---|---|
| Medium | `manifest.json` generator | `python3 cli/sopbook.py manifest --out manifest.json` produces a manifest MCP can consume directly |
| Low | Semantic duplicate detection | Identifies "one concept, two phrasings"; false-positive rate acceptable under manual sampling |
| Low | Single-language flat repository support | Repositories without `locales/` can be checked directly |
| Low | Native-speaker review for English | Naturalness confirmed beyond passing structural checks, document by document |

**Things we will not do**

- No code linter (conflict of responsibility)
- No automatic translation (destroys structural fingerprints)
- No static site (to keep plain Markdown portable)
- No commitment to timelines for new languages
- No releases and no tags (this is a continuously maintained handbook; version fixed at `1.0.0`)


---

## 18. Contributing

### 18.1 What is welcome

| Welcome | Not welcome |
|---|---|
| Pointing out ambiguous or missing field definitions in a specification | Typo-only PRs (unless batch) |
| New language translations (must pass `xcheck`) | Translations not verified by `xcheck` |
| Pointing out checker logic errors (like the `has_related` case) | Loosening criteria just to "make CI green" |
| Adding counter-examples from real projects | Rewriting specifications into a stack-specific guide |
| Improvements to structural check rules | Introducing third-party dependencies |

### 18.2 Contribution flow

1. Read the [contribution guide specification](./locales/en-US/contribution-guide-specification.md) and [hard rules](./locales/en-US/hard-rules.md).
2. Changing a specification: edit the master under `locales/zh-CN/`, then synchronise `locales/en-US/`.
3. Changing code: run all gates.

```bash
python3 cli/sopbook.py check --path . --lang all
python3 cli/sopbook.py xcheck --path . --reference zh-CN --lang all
python3 cli/sopbook.py termcheck --path . --lang all
python3 cli/sopbook.py optimize --path . --lang all      # expect "planned fixes: 0"
python3 -m unittest cli.test_core -v
python3 -m unittest discover -s mcp -p 'test_*.py' -v
```

4. Write commit messages per the [commit message specification](./locales/en-US/commit-message-specification.md) (Conventional Commits).

### 18.3 Hard requirements for a new language

| Requirement | How it is checked |
|---|---|
| 69 files present | `ls locales/xx-XX/*.md \| wc -l` → 69 |
| Index page link order matches the baseline | `xcheck` |
| Glossary terms kept in original form | `termcheck` |
| Every file has a responsibility statement | `check` |
| Every file has a trailing "Related Files" section | `check` |

### 18.4 Code of conduct and submission entry points

Follow the [code of conduct specification](./locales/en-US/code-of-conduct-specification.md). Technical argument may be sharp; personal attacks are not.

| File | Purpose |
|---|---|
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | How to take part, branch model, commit format, the seven gate commands and a PR self-check list |
| [`SECURITY.md`](./SECURITY.md) | Supported versions, private reporting entry, and an **attack-surface definition** (what counts as a security issue and what does not) |
| [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) | Our pledge, expected behaviour, four enforcement levels and a reporting channel |

---

## 19. License

Copyright © 2026 ntars. Licensed under MIT.

| Scope | License |
|---|---|
| All content (`locales/`, `cli/`, `mcp/`, `skill/`, `expert/`, documents) | **MIT** |
| Project name, icons, trademarks | **Not licensed with the code** |

Full text in [LICENSE](./LICENSE). Specification content in every language is equally covered by MIT.

**Third-party components**: none at runtime. See [THIRD-PARTY.md](./THIRD-PARTY.md).

---

## 20. THIRD-PARTY.md Compliance Statement

### 20.1 Third-party components

| Component | Status |
|---|---|
| Third-party runtime dependencies | **None** |
| Build tool dependencies | **None** (no `pip install`, no `package.json`) |
| CI Actions | `actions/checkout@v4`, `actions/setup-python@v5` (official, MIT, not vendored) |
| Precompiled binaries | **None** |

Full statement in [THIRD-PARTY.md](./THIRD-PARTY.md).

### 20.2 Assets and data sources

| Asset | Source |
|---|---|
| Specification text in Chinese and English | Written in this repository, not translated from third-party documents |
| README template research report | Leading open-source READMEs are described and compared as research subjects only; no body text is copied; links point to the original repositories |
| `expert/avatars/expert.png` | Made for this repository |
| Badges | External image links generated by GitHub Actions, shields.io; not stored in the repository |

### 20.3 Trademark statement

- `sopbook` is the project name
- No third-party trademark is used as a project identifier
- Uses of names such as `GitHub` and `Python` are descriptive references

### 20.4 Disclaimer

Specification content is provided "as is" for reference and **does not constitute legal advice or professional consulting**. Evaluate applicability and verify results before use. The English disclaimer is in [`locales/en-US/disclaimer.md`](./locales/en-US/disclaimer.md), with the Chinese edition in [`locales/zh-CN/免责声明.md`](./locales/zh-CN/免责声明.md).

### 20.5 Consistency requirements (self-check)

Per section 2 of this repository's [`third-party-specification.md`](./locales/en-US/third-party-specification.md), the component and license information in THIRD-PARTY.md must be fully consistent with README chapter 6 (tech stack and dependencies), chapter 19 (license), and chapter 20 (THIRD-PARTY.md compliance statement):

| Item | THIRD-PARTY.md | README §6 | README §19 | Consistent |
|---|---|---|---|---|
| License | MIT | — | MIT | ✅ |
| Copyright holder | ntars | — | ntars | ✅ |
| Third-party runtime dependencies | None | None | None | ✅ |

### 20.6 Redistribution requirements

1. Keep `LICENSE` and `THIRD-PARTY.md`
2. If you modify the content, note the modification at the changed location
3. Do not imply the original author endorses derivative works
4. Register each third-party dependency in `THIRD-PARTY.md` when one is introduced

---

## Related Files

- English entry (index of 68 specifications): [`locales/en-US/README.md`](./locales/en-US/README.md)
- Specification selection guide (read first to scope the set): [`locales/en-US/specification-selection-guide.md`](./locales/en-US/specification-selection-guide.md)
- Lifecycle mapping table (locate specifications by stage): [`locales/en-US/lifecycle-mapping-table.md`](./locales/en-US/lifecycle-mapping-table.md)
- README 20-section standard template: [`locales/en-US/readme-standard-template.md`](./locales/en-US/readme-standard-template.md)
- Contributing (branches, commits, seven gates, PR self-check): [`CONTRIBUTING.md`](./CONTRIBUTING.md)
- Private vulnerability reporting and attack-surface definition: [`SECURITY.md`](./SECURITY.md)
- Community code of conduct: [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md)
- Changelog: [`CHANGELOG.md`](./CHANGELOG.md)
- Architecture: [`docs/architecture.md`](./docs/architecture.md) · API and module reference: [`docs/api.md`](./docs/api.md)
- Naming: [`docs/naming.md`](./docs/naming.md) · Release policy: [`docs/release.md`](./docs/release.md)
- Third-party and asset statement: [`THIRD-PARTY.md`](./THIRD-PARTY.md)

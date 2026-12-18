# LICENSE Specification

> What this file solves: defines the SPDX annotation of the project license, LICENSE full-text requirements, the position of the copyright line, the GitHub detection mechanism, the file layout for a single license, and the rule that nothing may be written before confirmation.

## 1. Basic Rules

1. The project license must be explicitly written in the README using its SPDX identifier, and a corresponding LICENSE file must be provided.
2. The LICENSE file must be the official English full text of that license; terms must not be deleted or altered. Rewording, reordering paragraphs, or reformatting as Markdown all cause automatic detection to fail.
3. The copyright line is placed at the top of the file or in Chapter 19 of the README; see [README Section Specification](./readme-sections-specification.md) for the format.

## 2. GitHub Detection Mechanism

GitHub determines a repository's license using the open-source licensee tool. The result drives the repository page badge, the API `license` field, and whether the repository is returned by `license:` keyword searches. The rules are:

1. Only two locations are scanned: the project root, and a top-level `LICENSES/` directory. Files with similar names inside `locales/`, `docs/`, or other subdirectories do not participate.
2. Root files are scored by filename, highest wins: `LICENSE` scores 1.00, `LICENSE.md` 0.95, `COPYING` 0.90, suffixed forms such as `LICENSE-MIT` 0.70.
3. Inside a top-level `LICENSES/` directory, a filename in SPDX identifier format with a `.txt`, `.md`, `.markdown`, or `.html` extension scores 1.00; anything else scores 0.00.
4. File content must closely match the official full text of that license. A file containing only a statement like "This project uses the X license" will not be detected, and any result it produces is a non-standard value.
5. When multiple distinct licenses are detected, the project-level result may omit a specific license, and the repository page shows `View license` or `Other`.
6. Natural-language statements in the README do not participate. Writing "This project is MIT licensed" does not make it detected as MIT.

Therefore: **the README statement and the LICENSE file are two independent mechanisms, and both are required.** When several license files exist at the root, which one is finally reported depends on both filename score and content match and is not predictable; in measurement, dual-licensed repositories reported only one of the two.

## 3. File Layout for a Single License

The repository uses one license only; it is not split by directory or by file. The layout is fixed:

1. The root `LICENSE` holds the official English full text of that license, and it is the only copy in the repository.
2. The root `THIRD-PARTY.md` records third-party components, assets and trademarks only. It is not a license file and takes no part in license detection.
3. Chapter 19 of the README states the SPDX identifier, the copyright line and the trademark position; this is the place where information is not lost for human readers.
4. Do not add a second license file (`LICENSE-MIT`, `COPYING` and the like). With several licenses at the root, which one gets reported depends on filename scoring together with content matching; in practice a dual-license repository reports only one of them, so only one license is declared to the outside. The top-level `LICENSES/` directory is used only when REUSE compliance is genuinely required; a fully green `reuse lint` costs a detection result that may degrade to a non-standard value.
5. A license carried by a third-party component (an Apache-2.0 dependency, for example) does not change this project's license; register it in `THIRD-PARTY.md` and meet its attribution obligations. When parts genuinely need different licenses, split the repository instead of layering licenses inside one repository.

## 4. Disclaimer Requirements

License texts have legal effect. Templates and tooling provide only decision rules and file layout guidance, not legal advice.

1. Chapter 19 of the README must contain a disclaimer stating that the license choice is confirmed by the project owner.
2. The disclaimer must match the one in THIRD-PARTY.md; it must not exist in one place and be missing in the other.
3. Do not claim that "compliance review is complete." State only that "the file layout and SPDX annotations have been checked against the rules for completeness."
4. The legal effect of a license follows the license text itself. Descriptive text inside the repository is an index only and does not alter the terms.

## Related Files

- A missing LICENSE blocks push; this is hard rule H2, see [Hard Rules](./hard-rules.md)
- For dependency license compatibility determination, see [Open Source Compliance Specification](./open-source-compliance-specification.md)
- For the standalone file of third-party declarations, see [THIRD-PARTY.md Specification](./third-party-specification.md)
- License accuracy belongs to gates G7/G8; see [Quality Gates](./quality-gate.md)

# Version Management Specification

> What this file solves: Defines where version numbers start, their format, increment basis, and linkage, ensuring the version number consists only of digits, is tool-parseable, and stays consistent with release artifacts.

## 1. Specification Clauses

1. Version numbers use three numeric positions: `MAJOR.MINOR.PATCH`.
2. **The starting point for released projects is `1.0.0`**: the first publishable version is written `1.0.0`, never `0.0.1` or `0.1.0`; prototype projects without a compatibility promise may start at `0.x` per clause 10.
3. **Release (正式版) version numbers allow only decimal digits and dots**: no letters, no years or dates, no build serial numbers.
4. Released version numbers must never be reused.
5. Breaking changes must be handled centrally in a major version bump, with a migration path provided.
6. The version number and the tag are identical, and **the tag is written as plain digits**: `1.0.0`, without a `v` prefix (see [Push and Release Specification](./push-and-release-specification.md)).
7. Wherever a release version number appears (`VERSION` / `package.json` / `pubspec.yaml` / badges / installer metadata / Release title), write plain digits, never `v1.0.0`.
8. **Choose the versioning mode by project shape**: projects that ship artifacts externally prefer semantic versioning; high-frequency online services may use calendar versioning (`YYYY.MM.PATCH`); continuously maintained documents / specifications / handbooks that do not publish releases may lock the version (default `1.0.0`) permanently.
9. **Projects that do not publish releases** are not required to bump versions, tag, create Releases, or write per-version migration guides; changes are recorded by date per the [Changelog Specification](./changelog-specification.md), and the version field serves only as an external identifier.
10. Projects still in prototype exploration without a compatibility promise may start at `0.x`, with the README marked "experimental, interfaces may change"; they move to `1.0.0` once stable.

## 2. Version Number Format and Increment Basis

For released projects, the industry default is standard semantic versioning (SemVer), the convention for the three positions:

| Position | Meaning (plain language) | Increment Condition | Triggering Commit Type | Example |
| --- | --- | --- | --- | --- |
| MAJOR (first) | Major release — old code may break | Incompatible / breaking changes | `feat!:` / `fix!:` / `BREAKING CHANGE:` | `1.9.2 → 2.0.0` |
| MINOR (second) | Medium release — new features, old code still works | Backward-compatible new features | `feat` | `1.2.3 → 1.3.0` |
| PATCH (third) | Small release — fixes only | Backward-compatible bug fixes | `fix` | `1.2.3 → 1.2.4` |

Rules that follow from the table:

- Bumping a higher position **resets the lower ones to zero**: `1.9.2 → 2.0.0` (not `2.0.2`), `1.2.3 → 1.3.0` (not `1.3.3`).
- Only one position increases per release; when both `feat` and a breaking change are present, take the highest position and fold the rest into that release.
- Documentation-only, CI-only, or refactor-only changes with no user-visible effect need no version bump; publish them together with the next functional release.

**Release and pre-release are two separate channels**:

| Channel | Version shape | Tag | Purpose |
| --- | --- | --- | --- |
| Release | `MAJOR.MINOR.PATCH`, digits only, e.g. `1.4.0` | `1.4.0` | External delivery, archiving, production deployment |
| Pre-release | `MAJOR.MINOR.PATCH-<label>.N`, e.g. `1.4.0-beta.1`, `1.4.0-rc.1` | `1.4.0-beta.1` | Internal test, public beta, release candidate — for designated testers only |

Pre-release channel rules:

- Labels follow the three industry tiers: `-alpha.N` (internal / closed testing) → `-beta.N` (public beta / external trial) → `-rc.N` (release candidate, feature-frozen, blocking defects only); the sequence number starts at `1`.
- A pre-release version must **not** become the long-term source of truth for the release version field; the source of truth only moves to `1.4.0` when the release ships.
- **A release always drops the suffix**: `1.4.0-rc.3`, once validated, ships as `1.4.0` — never deliver `-rc.3` as the released version, and never leave letters in a release artifact.
- Pre-releases do not enter the main version sequence of `CHANGELOG.md`; if a record is needed, use a dedicated "Pre-release" section or GitHub's `prerelease` flag.
- A release of `MAJOR.MINOR.PATCH` may only ship after its pre-release series for that number concludes; if a breaking change surfaces during pre-release, restart at `MAJOR+1.0.0` and run pre-release again.

**When shipping releases only** (the common case): use plain digits and do not manufacture a pre-release number. Opening the pre-release channel is the release manager's call — open it when external trial or staged validation is needed, otherwise stay purely numeric.

## 3. Version Decision Record Template

```markdown
## Version Decision: {{X.Y.Z}}

- Decision date: {{YYYY-MM-DD}}
- Decision maker: {{姓名}}
- Current version: {{X.Y.Z}}
- Target version: {{X.Y.Z}}
- Increment position: {{MAJOR / MINOR / PATCH}}
- Basis: {{列举触发的提交类型与变更内容}}

| Change | Commit Type | Related Requirement | Breaks Compatibility |
| --- | --- | --- | --- |
| {{变更描述}} | {{feat / fix / BREAKING CHANGE}} | {{REQ-NNN}} | {{是 / 否}} |

- Breaking change handling: {{迁移指南链接 / 不适用}}
- Changelog entry: {{链接}}
- Tag: {{X.Y.Z}}
- Release check: {{已通过 / 待通过}}
```

## 4. Version Ledger Template

```markdown
# Version Ledger: {{项目名称}}

| Version | Release Date | Type | Main Changes | Tag | Changelog | Status |
| --- | --- | --- | --- | --- | --- | --- |
| {{X.Y.Z}} | {{YYYY-MM-DD}} | {{主版本 / 次版本 / 修订}} | {{一句话}} | {{X.Y.Z}} | {{链接}} | {{当前 / 历史 / 已废弃}} |

Status: Current / Historical / Deprecated / Superseded
```

## 5. Field Definitions

| Field | Required | Type | Filling Guidance | Example |
| --- | --- | --- | --- | --- |
| Current version | Yes | `X.Y.Z` | Consistent with the most recent tag | `1.2.3` |
| Target version | Yes | `X.Y.Z` | Increment only one position | `1.3.0` |
| Increment position | Yes | Enum | MAJOR / MINOR / PATCH | `MINOR` |
| Basis | Yes | List | List the triggering changes; "routine update" is prohibited | `Added TOML support` |
| Breaking change handling | Conditionally required | Link | Required when MAJOR is incremented | `[Migration Guide]` |
| Changelog entry | Yes | Link | Points to the corresponding version section | `[1.3.0]` |
| Tag | Yes | `X.Y.Z` | One-to-one with the version number, no `v` | `1.3.0` |
| Version source of truth | Yes | Path | The single authoritative version file | `VERSION` / `package.json` |
| Release date | Yes | `YYYY-MM-DD` | Based on the tag date | `2026-11-20` |
| Status | Yes | Enum | Current / Historical / Deprecated / Superseded | `Current` |

## 6. Filling Instructions

1. **Single-position increment**: Increment only one position per release; when feat and BREAKING CHANGE coexist, take the highest position (MAJOR), and fold the remaining changes into that version.
2. **Centralized breaking changes**: Merge multiple breaking changes into the same major version release, avoiding consecutive MAJOR increments.
3. **No reuse**: Released version numbers are permanently occupied; when withdrawing a release, increment PATCH to release a revision, do not reuse the original number.
4. **Dual-channel principle**: A release must be digits-only; internal, beta, and release-candidate builds may carry `-alpha.N` / `-beta.N` / `-rc.N`. Pre-release is never a permanent form — once validated, ship the same number as a digits-only release.
5. **Consistency check**: The version number must be consistent in six places: source of truth, tag, changelog, Release Notes, deployment record, and version ledger. If inconsistent, the source of truth prevails and the rest are corrected.
6. **Linkage**: The increment basis comes from the type in [Commit Message Specification](./commit-message-specification.md); external descriptions are in [Changelog Specification](./changelog-specification.md); the upgrade path is in [Migration Guide Specification](./migration-guide-specification.md).

Common mistakes:

| Incorrect Wording | Problem | Correction |
| --- | --- | --- |
| `0.1.0` / `0.0.1` | Starting point is not 1.0.0 | Write `1.0.0` for the first release |
| Shipping `1.2.0-beta.1` as the released version | Pre-release mistaken for a release | Validate it, then ship `1.2.0`; `-beta.1` is for testers only |
| Ad-hoc pre-release labels (`-test`, `-dev`, `-pre`) | Channel semantics unclear | Use `-alpha.N` / `-beta.N` / `-rc.N` |
| `1.2.0-beta` without a sequence number | Multiple rounds of the same number are indistinguishable | Add the number: `-beta.1`, `-beta.2` |
| `v1.3.0` written into `VERSION` / badges | Carries a `v` prefix | Use plain digits `1.3.0`; the tag has no `v` either |
| `v2026.11` | Uses date as the semantic subject | Change to `2.1.0` |
| Two positions incremented in the same release | Semantic confusion | Increment only the highest position |
| Reusing a withdrawn version number | Artifacts cannot be distinguished | Increment PATCH to release a revision |
| MAJOR increment without a migration guide | Users cannot upgrade | Add a migration guide and link it |
| Version number exists only in the tag | Ledger and log inconsistent | Sync all six places |

## 7. Complete Example

```markdown
## Version Decision: 2.0.0

- Decision date: 2026-12-01
- Decision maker: Li Si
- Current version: 1.9.2
- Target version: 2.0.0
- Increment position: MAJOR
- Basis: The configuration file format changed from an object to a file path, an incompatible change.

| Change | Commit Type | Related Requirement | Breaks Compatibility |
| --- | --- | --- | --- |
| Configuration file pathification | BREAKING CHANGE | REQ-021 | Yes |
| Added TOML parsing | feat | REQ-001 | No |

- Breaking change handling: [Migration Guide 2.0]
- Changelog entry: [2.0.0]
- Tag: 2.0.0
- Release check: Passed
```

## Related Files

- Commit types and breaking markers: [Commit Message Specification](./commit-message-specification.md)
- Tag and Release Notes: [Push and Release Specification](./push-and-release-specification.md)
- Changelog entries: [Changelog Specification](./changelog-specification.md)
- Upgrade path: [Migration Guide Specification](./migration-guide-specification.md)
- Source of target version: [Roadmap Specification](./roadmap-specification.md)
- Version consistency in deployment records: [Deployment and Rollback Specification](./deployment-and-rollback-specification.md)

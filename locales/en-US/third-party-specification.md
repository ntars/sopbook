# THIRD-PARTY.md Specification

> What this file solves: Defines the seven parts that a THIRD-PARTY.md file must contain and the consistency requirements with the README, ensuring third-party declarations are in a standalone file and the information is accurate.

## 1. Standalone File

THIRD-PARTY.md must be a standalone file; it must not be merged with the README, nor replaced by a list in the README. It must contain the following parts:

1. **Project's own declaration**: Project name, copyright holder, year, license, SPDX identifier.
2. **Third-party component list**: Listed item by item according to the dependency manifest fields in the [Open Source Compliance Specification](./open-source-compliance-specification.md).
3. **License full-text appendix**: If a license requires the full text to be attached, attach the original text of each; the original text remains in English and is not translated.
4. **Modification declaration**: The locations and content of modifications to third-party code.
5. **Asset and data source declaration**.
6. **Disclaimer**: Retain the English original; a Chinese translation may be appended.
7. **Pending items**: Items whose license or copyright ownership cannot be verified must be explicitly marked as "pending confirmation".

## 2. Consistency Requirements

The component and license information in THIRD-PARTY.md and in the README Chapter 6 (Technology Stack and Dependency Manifest), Chapter 19 (Copyright and Licensing), and Chapter 20 (THIRD-PARTY.md Compliance Declaration) must be exactly consistent; there must be no discrepancies in versions, license identifiers, or copyright holders.

## 3. Declaring a single license

The project applies one license to the whole repository, with no layer split. The project's own declaration in Section 1 states a single license.

1. State the license name and SPDX identifier, matching the full text of the root `LICENSE` and Chapter 19 of the README word for word. Do not write `MIT` in one place and `MIT OR Apache-2.0` in another.
2. Third-party components, assets and trademarks are recorded only in Sections 2 and 5. They are not part of the project's own declaration and do not change this project's license.
3. Third-party licenses (an Apache-2.0 dependency, for example) are satisfied by attribution and by attaching their full text; they never justify a second license text inside this repository.
4. The disclaimer must use identical wording here and in Chapter 19 of the README, stating that the license choice is confirmed by the project owner and that tooling and templates do not constitute legal advice.

## Related Files

- For dependency manifest fields and collection methods, see [Open Source Compliance Specification](./open-source-compliance-specification.md)
- For license full-text requirements, see [LICENSE Specification](./license-specification.md)
- For related README sections, see [README Section Specification](./readme-sections-specification.md)
- Consistency belongs to gates G7–G9; see [Quality Gates](./quality-gate.md)

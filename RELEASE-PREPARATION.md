# MOLITOR Research — archival release preparation
Date: 2026-11-30. Proposed release plan; not an approved license or published release.

## Proposed scope and rights
Consider MIT for original software and CC BY 4.0 for original documentation and data where the author holds the relevant rights. These are proposals only. No license is granted by this document. Audit third-party code, dependencies, images, text and datasets for ownership, attribution and redistribution conditions before release. Do not apply a blanket license to third-party material. CC BY permits commercial reuse subject to its terms; author approval is required. Review the intended business model before granting rights.
References: https://opensource.org/license/mit ; https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/share-your-work/licensing-considerations/version4/

## Metadata and release procedure
Existing CITATION.cff and .zenodo.json contain creator and ORCID metadata; identity/profile confirmation and schema validation remain pending. Zenodo gives .zenodo.json precedence when both files exist (https://help.zenodo.org/docs/github/describe-software/zenodo-json/). Zenodo defaults to CC BY (https://help.zenodo.org/docs/deposit/describe-records/licenses/); do not rely on that default for mixed-rights software archives. Confirm how to represent the approved license scope before triggering an archive.
1. Complete RELEASE_CHECKLIST.md against a fixed commit. Review files included in archive, including third-party assets, confidential material and raw source excerpts.
2. Confirm author approval, version and license scope. Align citation and Zenodo metadata; validate both. Do not add a DOI until issued.
3. Confirm repository integration at https://zenodo.org/account/settings/github/ and verify archival configuration.
4. Publish approved GitHub release only after gates pass. Verify resulting archive, version DOI, file contents, license and author metadata. Add issued DOI to citation and project documentation as appropriate.
5. Link record to ORCID only after verifying author identity and DOI.

## Current decision
No release or license change authorized in this phase. Existing automated validation succeeded for a previous commit, not a final release. Browser checks, comprehensive claim audit, independent review, rights clearance and metadata verification remain incomplete. Consider a transparently labeled software/research draft release only if its own scope and rights are approved; do not present it as a peer-reviewed scientific study.

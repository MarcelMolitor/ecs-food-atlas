# Methodology and evidence boundaries

## Scope
The atlas is an independent educational reference on food constituents, plant compounds and reported relationships with the endocannabinoid system and related signaling pathways. It is not a systematic review or clinical guideline.

## Existing approach
The project distinguishes human, animal and laboratory evidence, identifies molecular targets, and links primary research using study identifiers where available. Mechanism categories (direct, indirect, uncertain) describe reported relationships, not clinical efficacy. The source register and version history support traceability.

## Recommended record-level audit before release
1. Resolve each DOI or PMID against the original publication.
2. Record compound, target, experimental model, species, exposure and measured outcome where reported.
3. Distinguish binding, functional activity, downstream signaling and observational associations.
4. Check duplicate identifiers and whether the source supports each individual claim.
5. Separate human dietary exposure and clinical outcomes from isolated compound or preclinical findings.
6. Mark unresolved claims as uncertain; record corrections and the audited version.

These are prospective release checks, not a declaration that all records have passed.

## Limitations
Coverage may be incomplete; no exhaustive search, formal risk-of-bias assessment or independent peer review is claimed. Molecular activity does not establish benefit from dietary consumption. This resource is not medical advice.

## Reproducibility
Use the archived release, its source register and commit history to identify the exact version. Report corrections through GitHub issues with a supporting primary source.

## MOLITOR Research — operational methods, draft v0.2
Date: 2026-11-30. This section consolidates existing procedures and observed workflow milestones. It does not retrospectively make targeted searches systematic or preregistered.

### Literature discovery and selection
Use the question-specific searches in [research protocols](evidence/RESEARCH-PROTOCOLS-v0.1.md). For future systematic execution, retain database, exact query, execution date, filters, counts, exported IDs, screening decisions and exclusion reasons. Record access restrictions and search deviations. Use reviews for discovery rather than primary evidence extraction. The existing 50 thematic notes are targeted AI-assisted literature notes, not a comprehensive corpus.

### Bibliographic and claim verification
Follow the five separate gates in [source quality policy](evidence/SOURCE-QUALITY.md): identifier, publication status, claim verification, methodological appraisal and independent review. Exact metadata matches are not verified claims. Preserve ambiguous identifiers, correction notices, conflicting values and missing source access. No automated numerical evidence-quality ranking.

### Extraction and synthesis
Use [evidence schema](evidence/evidence.schema.json) and retain original metric, unit, source location, species, tissue, assay, uncertainty, limitations and provenance. Distinguish binding, functional modulation, downstream expression and association. Separate human pharmacokinetics, clinical outcomes, animal and cellular evidence. Do not equate total, unconjugated and unbound concentration; do not infer dietary target engagement from isolated-compound potency. Quantitative pooling requires compatible endpoints and methods. Record discrepancies without silently resolving them.

### Hypothesis governance
Use [hypothesis register v0.2](evidence/hypotheses.v0.2.json). Maintain stable IDs, alternative explanations, endpoints, decision criteria and linked review notes. Proposed or inconclusive hypotheses must not be presented as discoveries. H002a is a subquestion with no completed protocol or experiment. Changes after reviewing evidence must be explicitly versioned. Independent review and prospective quantitative thresholds remain pending.

### Computational reproducibility
The browser tools implement theoretical enzyme inhibition, Hill response, receptor binding, normalized single-compartment PK and direct-effect PK/PD models. Model assumptions and hypothetical inputs must remain visible. Simulation outputs are not measured experimental data or individualized clinical predictions. Automated checks test mathematical implementation, not biological validity. The [validation run 46392462534](https://github.com/MarcelMolitor/ecs-food-atlas/actions/runs/46392462534) confirmed existing numerical tests and data export at commit d95b5a7507e74b0c574cc6e69a368f5d4ee826c9; later changes need new checks. Browser usability and independent model review remain pending.

### Data export and archiving
Follow [export documentation](evidence/DATA-EXPORT.md). Preserve original values and uncertainty; normalize compatible concentration units to nM and time to hours, without equating different metrics. Export JSON, CSV and SHA-256 manifest. Record exact commit and dataset version. Generated artifacts are not an archival DOI release. Follow [release checklist](RELEASE_CHECKLIST.md) before publishing; licensing and redistribution rights remain unresolved.

### Transparency and corrections
AI assistance is used for discovery, drafting and software development; source access, human verification and independent review must be stated separately. Record correction requests and supporting primary sources through GitHub issues. Do not claim peer review, systematic coverage, experiment completion, novelty or clinical efficacy without evidence. No completed comprehensive methodological appraisal is asserted.

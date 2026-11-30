# Phase 50 — Integrated ECS network
Date: 2026-11-30

## Scope
Conceptual synthesis of the preceding 49 thematic literature notes, not an independently validated molecular interaction network, systematic review, or experimental result. AI-assisted drafting. Earlier source references require independent verification.

## Network modules
1. Core ECS: CNR1/CB1, CNR2/CB2, AEA, 2-AG.
2. Related receptors: GPR55, GPR18, GPR119; do not classify all as established cannabinoid receptors.
3. Lipid synthesis and turnover: FAAH, MGLL, NAAA, DAGLA/B, NAPEPLD and alternative pathways.
4. Ion channels: TRPV, TRPA, TRPM, TRPC; channel-specific evidence required.
5. Immune signaling: NF-kB, JAK-STAT, NLRP3.
6. Cellular stress: NRF2, autophagy, mitophagy, apoptosis, ferroptosis.
7. Aging and metabolism: SIRT1, FOXO, AMPK, mTOR, FGF21, Klotho.
8. Neurotransmission: GABA, glutamate, dopamine, serotonin, acetylcholine, noradrenaline, adenosine.
9. Endocrine and microbiome: HPA/HPG axes, circadian regulation, leptin, ghrelin, SCFA, tryptophan metabolites.
10. Genetics and lipid trafficking: FABPs, genetic variants, epigenetics.

## Candidate core edges (established biochemical background; source-level audit pending)
- DAGLA/B -> 2-AG: synthesis from appropriate DAG substrates.
- MGLL -> 2-AG: hydrolysis.
- FAAH -> AEA: hydrolysis.
- AEA and 2-AG -> CB1/CB2: ligand-dependent receptor activation with distinct pharmacology.
- Presynaptic CB1 -> neurotransmitter release: inhibition at specific synapses, not universal network inhibition.

## Proposed edge data schema
edge_id, source_node, target_node, relation, direction, species, tissue, cell_type, intervention, concentration, assay, endpoint, PMID, DOI, source_verification_status, evidence_type, limitations, contradictory_evidence, reviewer, review_date. Each edge must be supported independently; co-membership in a module does not imply causality. Distinguish binding, functional modulation, expression, association, and hypothesis. Unknown values remain unknown.

## Release gates
Inventory all 50 notes and check existence. Verify each DOI/PMID against actual title and source, check corrections/retractions, extract exact endpoints and study conditions, record conflicting findings, deduplicate, document search strategy and AI assistance, check rights and choose licenses with owner approval, obtain independent scientific review where possible, create versioned release only after validation. Zenodo DOI not yet obtained. No new experiments performed. No clinical or dietary efficacy inferred. Atlas HTML unchanged.

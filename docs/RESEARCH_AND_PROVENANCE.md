# Research and Provenance

## Research planes

- [Research Astute — molecular-biology-research](https://github.com/Research-Astute/molecular-biology-research) — target private reusable research store; repository provisioning is pending its verified Actions receipt.
- Search Astutely — search execution, normalized result sets, source snapshots, deduplication, and query lineage; endpoint and connector verification remains active.
- Scientific authorities — canonical data providers indexed by stable accessions and versioned snapshots.

## Database coverage

The 26-provider candidate catalog currently lives in [Termux MonoRepo](https://github.com/timerloggedout-spec/termux-monorepo/blob/master/docs/proposals/active/cell-the-living-machine/DATA_SOURCES.yaml). After the private Research Astute repository is provisioned, the reusable registry will be seeded there and pinned by commit SHA.

Coverage includes:

- Structures: RCSB PDB, PDBe-KB, EMDB, BMRB, AlphaFold DB.
- Sequence and annotation: UniProtKB, EMBL-EBI Proteins API, NCBI, InterPro, Pfam, Ensembl.
- Interactions: IntAct/PSICQUIC, BioGRID, STRING.
- Pathways and reactions: Reactome, KEGG, BioCyc/EcoCyc, Gene Ontology, Rhea.
- Chemistry: ChEBI, PubChem.
- Kinetics: SABIO-RK, BRENDA.
- Cell context and expression: Cellosaurus, Human Protein Atlas, Expression Atlas.
- Literature: PubMed, PubMed Central, Europe PMC, Crossref.
- Education: PDB-101 and iJEP Studio.

Catalog inclusion indicates a candidate source. Adapter admission follows sample retrieval, API verification, attribution, license/terms, rate policy, versioning, and provenance review.

## Evidence classes

- Experimentally determined structure or measurement.
- Curated database annotation.
- Computational prediction.
- Primary literature claim.
- Educational representation.
- Gameplay abstraction.

Keep experimental coordinates, predicted structures, curated annotations, and educational representations distinct in every view.

## Required source record

`source_id`, canonical URL, database, accession, retrieval timestamp, release/revision, organism, experimental method, resolution/confidence where applicable, evidence class, attribution, license/terms, checksum, reviewer, and consuming content IDs.

## iJEP Studio seed corpus

The full uploads playlist inventory contains 125 unique video IDs. The first metadata pass records titles, URLs, publication labels, durations, view counts, thumbnails, and title-derived topic candidates.

Canonical inventory: `docs/proposals/active/cell-the-living-machine/research/ijep-studio-channel-inventory.json` in MonoRepo.

Per-video descriptions, transcripts, source links, PDB/EMDB accessions, technical comments, and asset rights are the next extraction pass. iJEP media and 3D assets carry reference-only status until their exact usage terms and permissions are recorded.

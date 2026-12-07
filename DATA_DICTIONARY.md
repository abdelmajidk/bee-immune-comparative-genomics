# Streamlined Public Release - v1.1.0

Standalone external biological sequences, genome annotations, transformed proteomes and generated sequence databases are excluded from this release.

Obtain external inputs directly from NCBI, UniProt and the applicable source databases using the documented accession numbers.

Historical checksums and identifier mappings are retained to support input reconstruction.

Historical manifests and documentation may refer to files retained only in the local research backup. This notice supersedes earlier statements about the inclusion of sequence inputs.

Independent workflow execution and external input reacquisition have not been tested.

Analytical tables and notebooks may retain source-derived annotations or sequence excerpts.

See docs/release_closeout/ for accession numbers and the excluded-file register.

---

# Data Dictionary

## General conventions

CSV and TSV files contain analytical tables, intermediate
results, validation evidence, and provenance information.

FASTA files contain included protein sequences and
representative proteomes.

JSON files contain workflow metadata, configurations,
and validation summaries.

IPYNB files contain computational notebooks.

XLSX files contain publication-oriented tables and
supplementary research data.

PDF and PNG files contain publication and supporting figures.

## Analytical resources

| Resource | Description |
|---|---|
| Comparative immune candidate inventories | Annotation-selected immune-related gene records |
| Consolidated family inventories | Curated comparative immune-related family assignments |
| Orthogroup tables | Candidate and full orthogroup representation |
| Domain validation tables | Protein domain evidence and targeted curation |
| Independent immune benchmark | Forward and reciprocal sequence-based candidate evidence |
| Genomic organization sensitivity | Sequence enrichment, spatial proximity, genomic span and GC analyses |
| Publication supplementary tables | Manuscript-oriented analytical evidence |
| Validation manifests | File integrity and provenance records |

## Interpretation

Annotation-selected candidates are not equivalent to a
complete functional immune gene inventory.

A candidate not selected by annotation screening is not
necessarily biologically absent.

Reciprocal best-hit evidence supports sequence-based
candidate identification but is not definitive proof of
functional equivalence.

Provisional gene model interpretations are hypotheses,
not experimentally confirmed coding architectures.

Detailed variable definitions and analytical procedures
are provided in the computational notebooks, supplementary
workbooks, source tables, and accompanying manuscript.

Historical documentation is retained under `docs/`.

# Streamlined Public Release - v1.1.0

Standalone external biological sequences, genome annotations, transformed proteomes and generated sequence databases are excluded from this release.

Obtain external inputs directly from NCBI, UniProt and the applicable source databases using the documented accession numbers.

Historical checksums and identifier mappings are retained to support input reconstruction.

Historical manifests and documentation may refer to files retained only in the local research backup. This notice supersedes earlier statements about the inclusion of sequence inputs.

Independent workflow execution and external input reacquisition have not been tested.

Analytical tables and notebooks may retain source-derived annotations or sequence excerpts.

See docs/release_closeout/ for accession numbers and the excluded-file register.

---

# Annotation-Aware Comparative Genomics of Immune-Related Genes Across Four Bee Species

## Release v1.1.0

Supporting research data, analytical evidence, computational
workflows, and publication materials for comparative immune
genomics across four bee species.

## Study organisms

- Megachile rotundata
- Apis mellifera
- Bombus terrestris
- Bombus impatiens

Drosophila melanogaster was used as an independent reference
for the immune gene benchmark.

## Release contents

This release integrates the original v1.0.0 research archive
with additional analyses and documentation prepared during
manuscript revision.

The principal additions include:

- Independent sequence-based immune gene benchmarking.
- Genomic organization sensitivity analyses.
- Revised manuscript figures and supplementary materials.
- Historical identifier and protein sequence validation.
- Additional analytical evidence and sequence inputs.
- Portable workflow copies and figure refinement scripts.
- External input acquisition and BLAST regeneration guidance.
- Software environment and release integrity documentation.

## Repository organization

- `data/`: Included analytical sequence inputs.
- `results/`: Analytical results and supporting evidence.
- `publication/`: Organized publication materials.
- `supplementary/`: Supplementary research materials.
- `notebooks/`: Original comparative analysis and manuscript
  figure notebooks.
- `portable_workflows/`: Additional workflow copies and
  figure refinement scripts.
- `docs/`: Provenance, validation, and release documentation.

## Principal notebooks

1. `notebooks/01_Comparative_Immune_Genomics_Analysis_clean.ipynb`
2. `notebooks/02_Manuscript_Figures_Tables_clean.ipynb`
3. `02_Revision_Validation_and_Benchmark.ipynb`

Additional historical and portable notebook copies are retained
for transparency. Some historical notebooks contain original
machine-specific paths.

## External resources

The study-reported RefSeq assembly accessions are:

| Species | RefSeq accession |
|---|---|
| Megachile rotundata | GCF_050947335.1 |
| Apis mellifera | GCF_003254395.2 |
| Bombus terrestris | GCF_910591885.1 |
| Bombus impatiens | GCF_000188095.3 |
| Drosophila melanogaster | GCF_000001215.4 |

The Drosophila accession is supported by the archived
acquisition command. The original bee acquisition metadata
were not recovered during final release preparation.

The bee accessions are retained as study-reported identifiers.
Independent confirmation of historical acquisition metadata
and remote byte-level file equivalence was not completed.

See `docs/external_input_reproduction/README.md`
for external resource acquisition and BLAST database
regeneration instructions.

## Computational reproducibility

The release preserves original analytical evidence,
selected sequence inputs, computational workflows,
and publication outputs.

Historical validation confirmed:

- 41,551 bee protein identifier mappings.
- 56 Drosophila reference isoforms.
- Five principal BLAST database input FASTAs.
- 72,353 protein records across those five FASTAs.

File integrity, identifier mapping, and sequence consistency
were verified during release preparation.

Independent end-to-end execution, external input
reacquisition, and BLAST database regeneration were not
tested in a separate computational environment.

Some external genome inputs, generated databases, and
complete upstream software outputs are not included.

The release should therefore be understood as a documented
research archive, rather than a fully self-contained,
independently execution-tested computational environment.

## Software environment

See `docs/release_closeout/software_environment.csv`.

Manuscript-reported software versions and versions observed
during final release preparation are distinguished.

## Citation

See `CITATION.cff`.

Previous version-specific DOI:

https://doi.org/10.5281/zenodo.24540935

Zenodo concept DOI:

https://doi.org/10.5281/zenodo.24540934

The v1.1.0 version-specific DOI will be assigned through
the Zenodo publication process.

GitHub repository:

https://github.com/abdelmajidk/bee-immune-comparative-genomics

## Licensing and third-party resources

CC BY 4.0 is the intended license for original research
data and documentation, subject to depositor confirmation
of the applicable rights.

Third-party sequences, annotations, and database-derived
materials retain their applicable source terms.

No separate software license is asserted.

Redistribution authorization must be confirmed before
public deposition of this release candidate.

See `docs/release_closeout/RESOURCE_PROVENANCE.md`.

## Integrity verification

`SHA256SUMS.txt` contains SHA-256 fingerprints for the
release payload, excluding the checksum manifest itself.

From the extracted release directory, verify using:

macOS:

    shasum -a 256 -c SHA256SUMS.txt

Linux:

    sha256sum -c SHA256SUMS.txt

Historical checksum manifests are retained as provenance
records and may describe earlier release states.
The root manifest applies to this release candidate.

# Streamlined Public Release - v1.1.0

Standalone external biological sequences, genome annotations, transformed proteomes and generated sequence databases are excluded from this release.

Obtain external inputs directly from NCBI, UniProt and the applicable source databases using the documented accession numbers.

Historical checksums and identifier mappings are retained to support input reconstruction.

Historical manifests and documentation may refer to files retained only in the local research backup. This notice supersedes earlier statements about the inclusion of sequence inputs.

Independent workflow execution and external input reacquisition have not been tested.

Analytical tables and notebooks may retain source-derived annotations or sequence excerpts.

See docs/release_closeout/ for accession numbers and the excluded-file register.

---

# External Input Acquisition and BLAST Regeneration

Release version: v1.1.0

## 1. Scope

This document describes the external genome resources, historical identifier transformations, and BLAST database construction commands associated with the comparative immune genomics study.

The release preserves analytical evidence, selected sequence inputs, notebooks, publication assets, and historical provenance records.

The release is not a fully self-contained, independently execution-tested computational environment. External resource retrieval and database regeneration have not been independently tested during release preparation.

## 2. External genome resources

| Species | RefSeq assembly | Resource role |
|---|---|---|
| Megachile rotundata | GCF_050947335.1 | Original focal bee genome |
| Apis mellifera | GCF_003254395.2 | Comparative bee genome |
| Bombus terrestris | GCF_910591885.1 | Comparative bee genome |
| Bombus impatiens | GCF_000188095.3 | Comparative bee genome |
| Drosophila melanogaster | GCF_000001215.4 | Independent immune gene benchmark |

The assembly accession register records the study assembly identifiers. Bee assembly identifiers should be checked against the archived assembly metadata before final publication.

The historical external acquisition input register contains the expected file paths, sizes, and SHA-256 fingerprints of excluded acquisition inputs.

See:

`../external_input_provenance/external_acquisition_input_register.csv`

## 3. Suggested bee genome acquisition commands

The following NCBI Datasets commands are suggested accession-based retrieval commands. They are not represented as recovered historical bee download commands and have not been executed during release preparation.

Run acquisition commands in a separate working directory, not inside the immutable release archive.

```bash
datasets download genome accession GCF_050947335.1 --include genome,gff3,protein --filename GCF_050947335.1_genome_annotation_protein.zip
datasets download genome accession GCF_003254395.2 --include genome,gff3,protein --filename GCF_003254395.2_genome_annotation_protein.zip
datasets download genome accession GCF_910591885.1 --include genome,gff3,protein --filename GCF_910591885.1_genome_annotation_protein.zip
datasets download genome accession GCF_000188095.3 --include genome,gff3,protein --filename GCF_000188095.3_genome_annotation_protein.zip
```

Extract the appropriate assembly-specific genomic FASTA, GFF3 annotation, and protein FASTA files. Inspect the downloaded package before assigning historical filenames.

Historical destination filenames are `genome.fna`, `annotation.gff`, and `proteins.faa` within the species-specific input directories recorded in the accession register.

Do not overwrite existing inputs. Compare acquired files against the historical SHA-256 fingerprints before using them for exact reproduction.

An assembly accession alone does not guarantee byte-identical annotation or protein files. NCBI annotation updates, archive metadata, and packaging changes may affect downloaded file checksums.

If a checksum differs, retain the acquired file separately and investigate its provenance. Do not silently substitute a different annotation release.

## 4. Historical Drosophila reference acquisition

The original archived NCBI Datasets command used version 18.34.0 and returned exit code 0.

Portable equivalent of the historical command:

```bash
datasets download genome accession GCF_000001215.4 --include protein,gff3 --filename GCF_000001215.4_protein_annotation.zip
```

The complete reference used FlyBase Release 6.54 annotation and contained 30,802 protein records.

The original command record is retained at:

`../../results/revision_validation/immune_gene_benchmark/dmel_complete_reference/dmel_download_command.json`

## 5. Historical protein identifier transformations

The representative bee proteomes contain 41,551 protein records across four species.

The BLAST-safe identifiers use the prefixes MROT, AMEL, BTER, and BIMP followed by an underscore and a six-digit sequential record number.

Historical mapping verification confirmed original gene identifiers, FASTA headers, sequential BLAST-safe identifiers, protein lengths, sequence content, SHA-256 fingerprints, and collision flags for all 41,551 records.

Two Apis mellifera records were associated with case-insensitive identifier collisions. Both historical collision flags were verified.

The reference isoform identifiers use the format `reference_gene__protein_accession`.

All 56 reference isoforms were validated against the historical selection audit and combined reference FASTA. The 18 representative proteins were also verified through the selection checks.

No identifier or sequence corrections were made during this documentation stage.

## 6. Principal BLAST database regeneration

Historical BLAST+ version: 2.16.0+.

Five principal protein databases are used in the revised immune gene benchmark. Their source FASTA files are included in this release.

Before regeneration, copy the release into a separate writable working directory. Execute the commands from the root of that working copy.

The following commands preserve the historical database titles and construction arguments, with portable relative paths.

These commands are documented but were not executed during release preparation.

### Megachile_rotundata_blast_safe

Expected protein records: 10,674

Input SHA-256: `3423b6d1dd4d3f84d0d4c5e21135125292a3ef88703e27b19d626ace02caa181`

```bash
mkdir -p results/revision_validation/immune_gene_benchmark/blast_safe_databases/Megachile_rotundata
makeblastdb -in results/revision_validation/immune_gene_benchmark/blast_safe_proteomes/Megachile_rotundata_blast_safe.faa -dbtype prot -parse_seqids -blastdb_version 5 -title Megachile_rotundata_BLAST_safe_proteome -out results/revision_validation/immune_gene_benchmark/blast_safe_databases/Megachile_rotundata/Megachile_rotundata_blast_safe
blastdbcmd -db results/revision_validation/immune_gene_benchmark/blast_safe_databases/Megachile_rotundata/Megachile_rotundata_blast_safe -dbtype prot -info
```

### Apis_mellifera_blast_safe

Expected protein records: 9,935

Input SHA-256: `fa91bdfd519f1daffc6b5c8cb0b2ef93cef4130865fc29003da0f52ee6425ac7`

```bash
mkdir -p results/revision_validation/immune_gene_benchmark/blast_safe_databases/Apis_mellifera
makeblastdb -in results/revision_validation/immune_gene_benchmark/blast_safe_proteomes/Apis_mellifera_blast_safe.faa -dbtype prot -parse_seqids -blastdb_version 5 -title Apis_mellifera_BLAST_safe_proteome -out results/revision_validation/immune_gene_benchmark/blast_safe_databases/Apis_mellifera/Apis_mellifera_blast_safe
blastdbcmd -db results/revision_validation/immune_gene_benchmark/blast_safe_databases/Apis_mellifera/Apis_mellifera_blast_safe -dbtype prot -info
```

### Bombus_terrestris_blast_safe

Expected protein records: 10,310

Input SHA-256: `51ba0415f1805b60f29b61f3f6edfbb504330445290369d1ab10313b4443bc8f`

```bash
mkdir -p results/revision_validation/immune_gene_benchmark/blast_safe_databases/Bombus_terrestris
makeblastdb -in results/revision_validation/immune_gene_benchmark/blast_safe_proteomes/Bombus_terrestris_blast_safe.faa -dbtype prot -parse_seqids -blastdb_version 5 -title Bombus_terrestris_BLAST_safe_proteome -out results/revision_validation/immune_gene_benchmark/blast_safe_databases/Bombus_terrestris/Bombus_terrestris_blast_safe
blastdbcmd -db results/revision_validation/immune_gene_benchmark/blast_safe_databases/Bombus_terrestris/Bombus_terrestris_blast_safe -dbtype prot -info
```

### Bombus_impatiens_blast_safe

Expected protein records: 10,632

Input SHA-256: `1596fe925726a11ca9ca2e85c48d1943f53e2c6ec2382eadc33b4fac6dba1670`

```bash
mkdir -p results/revision_validation/immune_gene_benchmark/blast_safe_databases/Bombus_impatiens
makeblastdb -in results/revision_validation/immune_gene_benchmark/blast_safe_proteomes/Bombus_impatiens_blast_safe.faa -dbtype prot -parse_seqids -blastdb_version 5 -title Bombus_impatiens_BLAST_safe_proteome -out results/revision_validation/immune_gene_benchmark/blast_safe_databases/Bombus_impatiens/Bombus_impatiens_blast_safe
blastdbcmd -db results/revision_validation/immune_gene_benchmark/blast_safe_databases/Bombus_impatiens/Bombus_impatiens_blast_safe -dbtype prot -info
```

### Dmel_GCF_000001215.4_complete

Expected protein records: 30,802

Input SHA-256: `89abbd45d03fab01b98bd66e419ad570a9fefe3060764ed98c264c1b47c99689`

```bash
mkdir -p results/revision_validation/immune_gene_benchmark/dmel_complete_reference/blast_database
makeblastdb -in results/revision_validation/immune_gene_benchmark/dmel_complete_reference/protein.faa -dbtype prot -parse_seqids -blastdb_version 5 -title Dmel_FlyBase_Release_6.54_complete -out results/revision_validation/immune_gene_benchmark/dmel_complete_reference/blast_database/Dmel_GCF_000001215.4_complete
blastdbcmd -db results/revision_validation/immune_gene_benchmark/dmel_complete_reference/blast_database/Dmel_GCF_000001215.4_complete -dbtype prot -info
```

## 7. Regenerated database validation

After database construction, confirm the expected protein counts using blastdbcmd. Extract all protein sequences using the extraction commands provided in the regeneration command register.

Compare extracted identifiers and protein sequences with the validated input FASTAs and historical sequence mapping records.

Apply the historical Drosophila accession normalization procedure where required. The archived notebook contains the original normalization and sequence-validation logic.

Generated BLAST database binary files are not required to have identical file-level SHA-256 fingerprints across software installations. Database content equivalence should instead be evaluated using identifiers, sequences, record counts, and historical mapping evidence.

The earlier representative-proteome database construction commands are preserved as historical evidence. They are not the recommended databases for the revised benchmark.

## 8. Redistribution and reproducibility limitations

Resource provenance and redistribution permissions must be reviewed before public release. Inclusion in this staging package does not itself establish redistribution authorization.

Historical identifier validation and file integrity verification have been completed. Independent end-to-end execution, external input reacquisition, and BLAST database regeneration remain untested.

No statistical analyses were repeated during preparation of this documentation.

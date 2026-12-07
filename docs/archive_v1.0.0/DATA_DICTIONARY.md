# Core CSV datasets

Column names below are reproduced from the archived files. Earlier candidate classifications are retained for provenance. Use consolidated_analysis_family and consolidated_domain_supported for final family and domain summaries. Coordinates and GC fractions are source-reported; consult notebooks for extraction conventions.

## `data/processed/chromosome_enrichment.csv`

Rows: 16

Columns: `seqid`, `n_genes`, `n_immune`, `length_bp`, `immune_fraction`, `genes_per_Mb`, `immune_per_Mb`, `odds_ratio`, `p`, `q_BH`

## `data/processed/comparative_immune_candidate_manual_review.csv`

Rows: 230

Columns: `species`, `gene_id`, `gene_symbol`, `seqid`, `start`, `end`, `description`, `cds_products`, `immune_categories`, `matched_patterns`, `specific_annotation_flags`, `ambiguous_annotation_flags`, `review_priority`, `manual_decision`, `manual_notes`

## `data/processed/comparative_immune_domain_consolidated_inventory_v3.csv`

Rows: 231

Columns: `species`, `gene_id`, `gene_symbol`, `seqid`, `start`, `end`, `representative_product`, `normalized_product`, `immune_categories`, `review_priority`, `manual_decision`, `manual_notes`, `standardized_family`, `ambiguity_flags`, `family_assignment_status`, `annotation_text_for_review`, `refined_family`, `evidence_tier`, `caution_flags`, `inventory_source`, `is_original_immune_candidate`, `orthogroup`, `proposed_family`, `primary_domain_evidence`, `sequence_level_finding`, `unresolved_question`, `curation_status`, `has_domain_supported_curation`, `analysis_family`, `new_proposed_family`, `new_curation_source`, `pre_consolidation_analysis_family`, `consolidated_analysis_family`, `consolidated_domain_supported`, `consolidated_curation_source`, `mapping_orthogroup`, `mapping_assignment_status`, `orthogroup_before_restoration`, `orthogroup_restored_from_mapping`, `orthogroup_mapping_source`

## `data/processed/comparative_immune_orthogroup_candidate_vs_full_counts_v3.csv`

Rows: 83

Columns: `orthogroup`, `Megachile_rotundata`, `Apis_mellifera`, `Bombus_terrestris`, `Bombus_impatiens`, `species_with_candidates`, `total_candidate_records`, `maximum_candidate_copies`, `minimum_candidate_copies`, `candidate_copy_variation`, `Megachile_rotundata_full_og_genes`, `Apis_mellifera_full_og_genes`, `Bombus_terrestris_full_og_genes`, `Bombus_impatiens_full_og_genes`, `species_with_orthologs`, `total_orthogroup_genes`, `full_og_copy_variation`, `candidate_representation_category`, `full_og_representation_category`, `candidate_missing_but_og_present`, `consolidated_analysis_family`

## `data/processed/comparative_immune_orthogroup_integrated.csv`

Rows: 230

Columns: `species`, `gene_id`, `gene_symbol`, `seqid`, `start`, `end`, `representative_product`, `normalized_product`, `immune_categories`, `review_priority`, `manual_decision`, `manual_notes`, `standardized_family`, `ambiguity_flags`, `family_assignment_status`, `annotation_text_for_review`, `refined_family`, `evidence_tier`, `caution_flags`, `orthofinder_gene_id`, `orthogroup`, `assignment_status`, `orthogroup_copies_Megachile_rotundata`, `orthogroup_copies_Apis_mellifera`, `orthogroup_copies_Bombus_terrestris`, `orthogroup_copies_Bombus_impatiens`, `orthogroup_total_genes`

## `data/processed/comparative_immune_refined_family_inventory.csv`

Rows: 230

Columns: `species`, `gene_id`, `gene_symbol`, `seqid`, `start`, `end`, `representative_product`, `normalized_product`, `immune_categories`, `review_priority`, `manual_decision`, `manual_notes`, `standardized_family`, `ambiguity_flags`, `family_assignment_status`, `annotation_text_for_review`, `refined_family`, `evidence_tier`, `caution_flags`

## `data/processed/comparative_immune_unselected_orthologs_v3.csv`

Rows: 119

Columns: `species`, `gene_id`, `orthofinder_gene_id`, `orthogroup`, `assignment_status`, `selected_immune_candidate`, `gene_symbol`, `description`, `mrna_products`, `cds_products`, `has_recovered_function`, `annotation_found`, `consolidated_analysis_family`, `species_with_candidates`, `species_with_orthologs`, `total_candidate_records`, `total_orthogroup_genes`, `species_has_selected_candidate`, `review_category`

## `data/processed/gene_features.csv`

Rows: 10500

Columns: `seqid`, `start`, `end`, `gene_id`, `name`, `biotype`, `description`, `product`, `protein_coding`, `length_bp`, `seq_length`, `keyword_hit`, `immune`, `gc_fraction`

## `data/processed/spatial_null_distribution.csv`

Rows: 2000

Columns: `permutation_close_pairs`

## `data/processed/spatial_permutation_test.csv`

Rows: 1

Columns: `observed_pairs`, `null_mean`, `null_ci_low`, `null_ci_high`, `p_clustering`, `p_dispersion`, `permutations`, `gap_bp`

## `data/validation/all_domain_supported_family_curation_30_records.csv`

Rows: 30

Columns: `species`, `gene_id`, `proposed_family`, `curation_source`
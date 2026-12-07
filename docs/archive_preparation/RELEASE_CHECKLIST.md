# Release checklist — version 1.0.0

## Historical preparation and validation notes

- Original repository files preserved except README.md (original saved in docs/archive_preparation/README_original.md).
- Six consolidated workbooks added from previously supplied files.
- Independently recalculated gene span U=648362, p=0.00089822256453955, delta=0.18804736709498604; GC U=580348.5, p=0.2627596460670786, delta=0.06342060056345766.
- Stored permutation counts: 2000, mean 3.4695, 115 >= 7, empirical upper-tail p=116/2001.
- Unselected ortholog dataset: 104 candidate-missing species records and 15 unselected paralogs.
 
## Release metadata and packaging

- [x] Version 1.0.0 and dataset title recorded.
- [x] Reserved version DOI 10.5281/zenodo.24540935 recorded.
- [x] CC BY 4.0 selected in Zenodo metadata.
- [x] README and citation metadata updated.
- [x] Archive checksum manifest regenerated and verified.

## Author checks before publication

- [ ] Confirm ORCID in creator metadata and rights to release all materials.
- [ ] Review notebooks and logs for sensitive information and local paths.
- [ ] Confirm journal repository requirements and final manuscript/supplementary caption alignment.
- [ ] Review final ZIP in the existing Zenodo draft and publish when appropriate.
- [ ] Verify DOI resolution after publication and update manuscript and GitHub citation.

## Reproducibility limitations

Exact annotation releases, analytical input filenames, full upstream outputs and complete environment information remain incompletely documented. Notebooks have not been rerun end to end. Historical manifests are not current archive manifests. This is a versioned collection of derived data and workflows, not a fully rerunnable pipeline.

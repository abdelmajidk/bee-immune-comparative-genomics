# ==========================================================
# Manuscript Assembly - Cell 32: CORRECTED FIGURE 3
# Comparative Immune-Related Family Composition
# ==========================================================

from pathlib import Path
import hashlib
import textwrap

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.colors import BoundaryNorm
from matplotlib.cm import ScalarMappable
from matplotlib.patches import Rectangle

print("=" * 75)
print("MANUSCRIPT ASSEMBLY CELL 32: FIGURE 3 LAYOUT CORRECTION")
print("=" * 75)

# --------------------------------------------------
# 1. Resolve project paths
# --------------------------------------------------

root = Path.cwd()

if not (root / "results").is_dir():
    if (root.parent / "results").is_dir():
        root = root.parent
    else:
        raise FileNotFoundError(
            "Cannot locate the project results directory."
        )

results_dir = root / "results"

figure_dir = Path('/Users/abdelmajidkassem/02_FSU_Research_Projects/03_BDSRG_Kassem_Projects/11-Leafcutting_Bee_Comp_Genomics/results/revision_validation/original_figure_refinements/Figure_3/figures')
manifest_dir = Path('/Users/abdelmajidkassem/02_FSU_Research_Projects/03_BDSRG_Kassem_Projects/11-Leafcutting_Bee_Comp_Genomics/results/revision_validation/original_figure_refinements/Figure_3/manifests')
caption_dir = Path('/Users/abdelmajidkassem/02_FSU_Research_Projects/03_BDSRG_Kassem_Projects/11-Leafcutting_Bee_Comp_Genomics/results/revision_validation/original_figure_refinements/Figure_3/captions')

for directory in [figure_dir, manifest_dir, caption_dir]:
    directory.mkdir(parents=True, exist_ok=True)

source_paths = {
    "consolidated_inventory":
        results_dir / "tables"
        / "comparative_immune_domain_consolidated_inventory_v3.csv",

    "main_table_3":
        results_dir / "manuscript/tables/main"
        / "Table_3_Comparative_Immune_Related_Families.csv",

    "supplementary_table_s5":
        results_dir / "manuscript/tables/supplementary"
        / "Table_S5_Complete_Comparative_Immune_Family_Matrix.csv",
}

for name, path in source_paths.items():
    assert path.is_file(), f"Missing {name}: {path}"

inventory = pd.read_csv(
    source_paths["consolidated_inventory"]
)

main_table = pd.read_csv(
    source_paths["main_table_3"]
)

supp_table = pd.read_csv(
    source_paths["supplementary_table_s5"]
)

species_order = [
    "Megachile_rotundata",
    "Apis_mellifera",
    "Bombus_terrestris",
    "Bombus_impatiens",
]

species_labels = [
    "M. rotundata",
    "A. mellifera",
    "B. terrestris",
    "B. impatiens",
]

# --------------------------------------------------
# 2. Reconstruct consolidated family counts
# --------------------------------------------------

assert len(inventory) == 231
assert len(main_table) == 24
assert len(supp_table) == 36

assert not inventory.duplicated(
    ["species", "gene_id"]
).any()

assert set(inventory["species"]) == set(species_order)

assert inventory[
    "consolidated_analysis_family"
].notna().all()

inventory = inventory.copy()

inventory["family_for_plot"] = (
    inventory["consolidated_analysis_family"]
    .astype(str)
    .str.strip()
)

assert inventory["family_for_plot"].ne("").all()

family_matrix = pd.crosstab(
    inventory["family_for_plot"],
    inventory["species"],
).reindex(
    columns=species_order,
    fill_value=0,
)

family_matrix.index.name = "analysis_family"
family_matrix.columns.name = None

family_matrix["total_analysis_records"] = (
    family_matrix[species_order].sum(axis=1)
)

family_matrix["species_with_candidates"] = (
    family_matrix[species_order].gt(0).sum(axis=1)
)

assert len(family_matrix) == 36

assert int(
    family_matrix["total_analysis_records"].sum()
) == 231

breadth = (
    family_matrix["species_with_candidates"]
    .value_counts()
    .reindex([1, 2, 3, 4], fill_value=0)
)

assert breadth.to_dict() == {
    1: 8,
    2: 4,
    3: 3,
    4: 21,
}

# --------------------------------------------------
# 3. Reconstruct targeted domain-supported counts
# --------------------------------------------------

domain_flag = (
    inventory["consolidated_domain_supported"]
    .astype(str)
    .str.strip()
    .str.lower()
)

assert domain_flag.isin(["true", "false"]).all()

supported = inventory.loc[
    domain_flag.eq("true")
].copy()

assert len(supported) == 30

supported_counts = (
    supported.groupby("family_for_plot")
    .size()
)

family_matrix["total_domain_supported_records"] = (
    supported_counts.reindex(
        family_matrix.index,
        fill_value=0,
    ).astype(int)
)

supported_by_species = pd.crosstab(
    supported["family_for_plot"],
    supported["species"],
).reindex(
    index=family_matrix.index,
    columns=species_order,
    fill_value=0,
)

assert int(
    family_matrix[
        "total_domain_supported_records"
    ].sum()
) == 30

# --------------------------------------------------
# 4. Select and order plotted families
# --------------------------------------------------

selected = family_matrix.loc[
    family_matrix["species_with_candidates"] >= 3
].copy()

selected = selected.sort_values(
    [
        "total_analysis_records",
        "species_with_candidates",
    ],
    ascending=[False, False],
    kind="stable",
)

assert len(selected) == 24

assert int(
    selected["total_analysis_records"].sum()
) == 213

assert int(
    selected[
        "total_domain_supported_records"
    ].sum()
) == 22

remaining = family_matrix.loc[
    family_matrix["species_with_candidates"] < 3
]

assert len(remaining) == 12

assert int(
    remaining["total_analysis_records"].sum()
) == 18

assert int(
    remaining[
        "total_domain_supported_records"
    ].sum()
) == 8

# --------------------------------------------------
# 5. Reconcile Supplementary Table S5
# --------------------------------------------------

supp_indexed = supp_table.set_index(
    "analysis_family"
)

assert supp_indexed.index.is_unique

assert set(supp_indexed.index) == set(
    family_matrix.index
)

supp_indexed = supp_indexed.reindex(
    family_matrix.index
)

for species in species_order:

    np.testing.assert_array_equal(
        supp_indexed[species].to_numpy(dtype=int),
        family_matrix[species].to_numpy(dtype=int),
    )

    domain_column = (
        f"{species}_domain_supported"
    )

    np.testing.assert_array_equal(
        supp_indexed[
            domain_column
        ].to_numpy(dtype=int),
        supported_by_species[
            species
        ].to_numpy(dtype=int),
    )

for column in [
    "total_analysis_records",
    "species_with_candidates",
    "total_domain_supported_records",
]:

    np.testing.assert_array_equal(
        supp_indexed[column].to_numpy(dtype=int),
        family_matrix[column].to_numpy(dtype=int),
    )

# --------------------------------------------------
# 6. Reconcile Main Table 3
# --------------------------------------------------

main_indexed = main_table.set_index(
    "Putative protein family"
)

assert main_indexed.index.is_unique
assert set(main_indexed.index) == set(selected.index)

main_indexed = main_indexed.reindex(
    selected.index
)

main_columns = {
    "M. rotundata (n)": "Megachile_rotundata",
    "A. mellifera (n)": "Apis_mellifera",
    "B. terrestris (n)": "Bombus_terrestris",
    "B. impatiens (n)": "Bombus_impatiens",
    "Total analysis records (n)":
        "total_analysis_records",
    "Species represented (n)":
        "species_with_candidates",
    "Domain-supported records (n)":
        "total_domain_supported_records",
}

for source_column, reconstructed_column in (
    main_columns.items()
):

    np.testing.assert_array_equal(
        main_indexed[
            source_column
        ].to_numpy(dtype=int),
        selected[
            reconstructed_column
        ].to_numpy(dtype=int),
    )

print("\n1. SOURCE VALIDATION")
print("-" * 75)

print("Consolidated records: 231")
print("Complete families: 36")
print("Plotted families: 24")
print("Plotted candidate records: 213")
print("Plotted domain-supported records: 22")
print("Main Table 3 reconciliation: PASS")
print("Supplementary Table S5 reconciliation: PASS")

# --------------------------------------------------
# 7. Prepare plotting data
# --------------------------------------------------

plot_data = selected.reset_index().copy()

plot_data.columns.name = None
plot_data.index.name = None

plot_data.insert(
    0,
    "family_plot_order",
    np.arange(1, len(plot_data) + 1),
)

plot_columns = [
    "family_plot_order",
    "analysis_family",
    *species_order,
    "total_analysis_records",
    "species_with_candidates",
    "total_domain_supported_records",
]

plot_data = plot_data[plot_columns]

heatmap_values = (
    selected[species_order]
    .to_numpy(dtype=int)
)

family_totals = (
    selected["total_analysis_records"]
    .to_numpy(dtype=int)
)

domain_totals = (
    selected["total_domain_supported_records"]
    .to_numpy(dtype=int)
)

n_families = len(selected)

family_labels = [
    textwrap.fill(
        family,
        width=45,
        break_long_words=False,
        break_on_hyphens=False,
    )
    for family in selected.index
]

# --------------------------------------------------
# 8. Configure figure
# --------------------------------------------------

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "xtick.labelsize": 9,
    "ytick.labelsize": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.dpi": 300,
})

# Explicit axes positions prevent the colorbar,
# species labels, and interpretive note from
# competing for the same space.

fig = plt.figure(
    figsize=(13.0, 11.5),
    facecolor="white",
)

# Axes coordinates: [left, bottom, width, height]
# The large left margin is reserved for full
# scientific family labels.

ax = fig.add_axes([
    0.35,
    0.16,
    0.43,
    0.73,
])

ax_summary = fig.add_axes([
    0.805,
    0.16,
    0.17,
    0.73,
], sharey=ax)

# --------------------------------------------------
# 9. Panel A: Heatmap
# --------------------------------------------------

bounds = [
    -0.5,
    0.5,
    1.5,
    2.5,
    3.5,
    4.5,
    6.5,
    9.5,
    13.5,
    17.5,
]

cmap = plt.get_cmap(
    "YlGnBu",
    len(bounds) - 1,
)

norm = BoundaryNorm(
    bounds,
    ncolors=cmap.N,
    clip=True,
)

ax.imshow(
    heatmap_values,
    aspect="auto",
    cmap=cmap,
    norm=norm,
    interpolation="nearest",
)

# Species labels are placed at the TOP,
# rather than rotated beneath the heatmap.

ax.set_xticks(np.arange(4))

ax.set_xticklabels(
    species_labels,
    rotation=0,
    ha="center",
    fontsize=11,
    fontstyle="italic",
)

ax.xaxis.tick_top()

ax.tick_params(
    axis="x",
    top=True,
    bottom=False,
    labeltop=True,
    labelbottom=False,
    length=0,
    pad=11,
)

ax.set_yticks(
    np.arange(n_families)
)

ax.set_yticklabels(
    family_labels,
    fontsize=10.5,
)

ax.tick_params(
    axis="y",
    left=False,
    right=False,
    length=0,
    pad=11,
)

ax.set_xticks(
    np.arange(-0.5, 4, 1),
    minor=True,
)

ax.set_yticks(
    np.arange(-0.5, n_families, 1),
    minor=True,
)

ax.grid(
    which="minor",
    color="white",
    linestyle="-",
    linewidth=1.4,
)

ax.tick_params(
    which="minor",
    bottom=False,
    top=False,
    left=False,
    right=False,
)

for i in range(n_families):

    for j in range(4):

        value = int(
            heatmap_values[i, j]
        )

        ax.text(
            j,
            i,
            str(value),
            ha="center",
            va="center",
            fontsize=11,
            fontweight=(
                "bold" if value >= 5 else "normal"
            ),
            color=(
                "white" if value >= 7
                else "#202020"
            ),
        )

ax.set_xlim(-0.5, 3.5)
ax.set_ylim(n_families - 0.5, -0.5)

for spine in ax.spines.values():
    spine.set_visible(False)

# --------------------------------------------------
# 10. Panel B: Family totals and domain support
# --------------------------------------------------

ax_summary.set_xlim(-0.5, 1.5)

ax_summary.set_xticks([0, 1])

ax_summary.set_xticklabels(
    [
        "Family\ntotal",
        "Domain-\nsupported",
    ],
    fontsize=11,
    ha="center",
)

ax_summary.xaxis.tick_top()

ax_summary.tick_params(
    axis="x",
    top=True,
    bottom=False,
    labeltop=True,
    labelbottom=False,
    length=0,
    pad=7,
)

ax_summary.tick_params(
    axis="y",
    left=False,
    right=False,
    labelleft=False,
    labelright=False,
    length=0,
)

summary_values = np.column_stack([
    family_totals,
    domain_totals,
])

for i in range(n_families):

    for j in range(2):

        value = int(
            summary_values[i, j]
        )

        if j == 0:
            facecolor = "#E7EDF2"
            fontcolor = "#202020"
        else:
            facecolor = (
                "#C9E9D9"
                if value > 0
                else "#F2F3F4"
            )
            fontcolor = (
                "#075E44"
                if value > 0
                else "#777777"
            )

        rectangle = Rectangle(
            (j - 0.48, i - 0.48),
            0.96,
            0.96,
            facecolor=facecolor,
            edgecolor="white",
            linewidth=1.2,
        )

        ax_summary.add_patch(rectangle)

        ax_summary.text(
            j,
            i,
            str(value),
            ha="center",
            va="center",
            fontsize=11,
            fontweight=(
                "bold"
                if value > 0
                else "normal"
            ),
            color=fontcolor,
        )

ax_summary.set_ylim(
    n_families - 0.5,
    -0.5,
)

for spine in ax_summary.spines.values():
    spine.set_visible(False)

# --------------------------------------------------
# 11. Panel titles
# --------------------------------------------------

# Figure-level titles remain independent of
# the axes and their top tick labels.

fig.text(
    0.35,
    0.965,
    "A  Consolidated records by family and species",
    ha="left",
    va="center",
    fontsize=12,
    fontweight="bold",
)

fig.text(
    0.805,
    0.965,
    "B  Family-level summary",
    ha="left",
    va="center",
    fontsize=12,
    fontweight="bold",
)

# --------------------------------------------------
# 12. Colorbar in reserved bottom region
# --------------------------------------------------

colorbar_ax = fig.add_axes([
    0.40,
    0.085,
    0.34,
    0.018,
])

colorbar = fig.colorbar(
    ScalarMappable(
        norm=norm,
        cmap=cmap,
    ),
    cax=colorbar_ax,
    orientation="horizontal",
    ticks=[
        0, 1, 2, 3, 4,
        6, 9, 13, 17,
    ],
)

colorbar.ax.tick_params(
    labelsize=10,
    length=3,
    pad=4,
)

colorbar.set_label(
    "Consolidated records per family and species",
    fontsize=11,
    labelpad=8,
)

# --------------------------------------------------
# 13. Interpretive note in separate bottom region
# --------------------------------------------------

fig.text(
    0.50,
    0.018,
    "Note: A zero indicates no candidate record "
    "assigned to the corresponding family and species "
    "in the consolidated inventory;\n"
    "it does not establish gene absence or "
    "evolutionary loss.",
    ha="center",
    va="center",
    fontsize=9.5,
    color="#444444",
)

# --------------------------------------------------
# 14. Export corrected figure
# --------------------------------------------------

figure_stem = (
    "Figure_3_Comparative_Immune_Related_"
    "Family_Composition"
)

pdf_file = figure_dir / f"{figure_stem}.pdf"
png_file = figure_dir / f"{figure_stem}.png"

plot_data_file = (
    manifest_dir / "Figure_3_plotting_data.csv"
)

provenance_file = (
    manifest_dir / "Figure_3_source_provenance.csv"
)

validation_file = (
    manifest_dir / "Figure_3_validation.csv"
)

caption_file = (
    caption_dir / "Figure_3_caption.txt"
)

fig.savefig(
    pdf_file,
    format="pdf",
    dpi=300,
    facecolor="white",
    bbox_inches="tight",
    pad_inches=0.12,
)

fig.savefig(
    png_file,
    format="png",
    dpi=300,
    facecolor="white",
    bbox_inches="tight",
    pad_inches=0.12,
)

plt.show()
plt.close(fig)

plot_data.to_csv(
    plot_data_file,
    index=False,
)

# --------------------------------------------------
# 15. Source provenance
# --------------------------------------------------

def sha256(path):

    digest = hashlib.sha256()

    with path.open("rb") as handle:

        for block in iter(
            lambda: handle.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()

provenance_roles = {
    "consolidated_inventory":
        "Candidate counts, family assignments, "
        "and targeted domain-supported flags",

    "main_table_3":
        "Independent verification of the "
        "24 displayed families",

    "supplementary_table_s5":
        "Independent verification of the "
        "complete 36-family inventory",
}

provenance = pd.DataFrame([
    {
        "manuscript_number": "Figure 3",
        "source_file": str(
            path.relative_to(root)
        ),
        "source_sha256": sha256(path),
        "contribution": provenance_roles[name],
    }
    for name, path in source_paths.items()
])

provenance.to_csv(
    provenance_file,
    index=False,
)

# --------------------------------------------------
# 16. Manuscript caption
# --------------------------------------------------

caption = (
    "Figure 3. Comparative representation of "
    "immune-related candidate families across "
    "four bee species."
)

caption_body = '(A) Heatmap of 24 putative protein families represented by consolidated analysis records in at least three of the four species. Each cell shows the number of consolidated analysis records assigned to the indicated family and species. Families are ordered by decreasing total record counts. Family labels retain domain-support qualifiers and catalytic-residue annotations. (B) Total consolidated analysis records per family and the subset with targeted domain-supported family curation. The displayed families contain 213 of 231 consolidated records and 22 of 30 domain-supported records. The remaining 12 families contain 18 records, including eight with targeted domain-supported curation, and are documented in Table S3. These counts describe the consolidated candidate inventory rather than exhaustive gene-family repertoires. A zero indicates that no candidate record was assigned to the corresponding family and species within the consolidated inventory, rather than confirmed gene absence or evolutionary loss. Targeted domain-supported curation does not establish experimentally validated immune function.'

caption_file.write_text(
    caption + "\n\n" + caption_body + "\n",
    encoding="utf-8",
)

# --------------------------------------------------
# 17. Validate plotting-data round trip
# --------------------------------------------------

saved_plot_data = pd.read_csv(
    plot_data_file
)

plot_data_for_check = plot_data.copy()

plot_data_for_check.columns.name = None
plot_data_for_check.index.name = None

saved_plot_data.columns.name = None
saved_plot_data.index.name = None

pd.testing.assert_frame_equal(
    plot_data_for_check,
    saved_plot_data,
    check_dtype=False,
    check_names=False,
    rtol=1e-10,
    atol=1e-12,
)

assert saved_plot_data[
    "analysis_family"
].tolist() == list(selected.index)

assert int(
    saved_plot_data[
        "total_analysis_records"
    ].sum()
) == 213

assert int(
    saved_plot_data[
        "total_domain_supported_records"
    ].sum()
) == 22

# --------------------------------------------------
# 18. Verify figure and provenance integrity
# --------------------------------------------------

assert pdf_file.stat().st_size > 10_000
assert png_file.stat().st_size > 10_000

with pdf_file.open("rb") as handle:
    assert handle.read(5) == b"%PDF-"

with png_file.open("rb") as handle:
    assert handle.read(8) == b"\x89PNG\r\n\x1a\n"

assert len(provenance) == 3

for _, record in provenance.iterrows():

    source_file = root / record["source_file"]

    assert source_file.is_file()

    assert (
        sha256(source_file)
        == record["source_sha256"]
    )

caption_text = caption_file.read_text(
    encoding="utf-8"
)

assert "Figure 3." in caption_text
assert "213 of 231" in caption_text
assert "22 of 30" in caption_text

# --------------------------------------------------
# 19. Write validation manifest
# --------------------------------------------------

validation = pd.DataFrame([
    {
        "check": "Consolidated inventory",
        "status": "PASS",
        "detail": "231 candidate records",
    },
    {
        "check": "Complete family inventory",
        "status": "PASS",
        "detail": "36 analysis families",
    },
    {
        "check": "Plotted family selection",
        "status": "PASS",
        "detail": "24 families represented in >=3 species",
    },
    {
        "check": "Plotted candidate coverage",
        "status": "PASS",
        "detail": "213 of 231 records",
    },
    {
        "check": "Targeted domain-supported coverage",
        "status": "PASS",
        "detail": "22 of 30 records",
    },
    {
        "check": "Main Table 3 reconciliation",
        "status": "PASS",
        "detail": "All displayed counts agree",
    },
    {
        "check": "Supplementary Table S5 reconciliation",
        "status": "PASS",
        "detail": "All 36 family counts agree",
    },
    {
        "check": "Plotting-data export",
        "status": "PASS",
        "detail": "CSV round-trip verified",
    },
    {
        "check": "Corrected layout",
        "status": "PASS",
        "detail": (
            "Top species labels; dedicated colorbar "
            "and explanatory-note regions"
        ),
    },
    {
        "check": "Figure exports",
        "status": "PASS",
        "detail": "PDF and PNG file integrity verified",
    },
    {
        "check": "Source provenance",
        "status": "PASS",
        "detail": "Three SHA-256-verified sources",
    },
])

validation.to_csv(
    validation_file,
    index=False,
)

# --------------------------------------------------
# 20. Final report
# --------------------------------------------------

print("\n2. OUTPUT FILES")
print("-" * 75)

for path in [
    pdf_file,
    png_file,
    plot_data_file,
    provenance_file,
    validation_file,
    caption_file,
]:
    print(path.relative_to(root))

print("\n3. VALIDATION")
print("-" * 75)

print(validation.to_string(index=False))

print("\n4. LAYOUT CHANGES")
print("-" * 75)

print("Species labels moved to top: YES")
print("Heatmap and summary rows aligned: YES")
print("Separate colorbar region: YES")
print("Separate explanatory-note region: YES")
print("Full family descriptions retained: YES")
print("Original source files modified: NO")

print(
    "\nManuscript Assembly Cell 32 "
    "layout correction completed successfully."
)
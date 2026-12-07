# ==========================================================
# Cell 135B - Refine and Export Publication-Quality Figure 3
# ==========================================================

from pathlib import Path
import hashlib
import textwrap

import nbformat
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from PIL import Image

print("=" * 75)
print("CELL 135B: PUBLICATION-QUALITY FIGURE 3 REFINEMENT")
print("=" * 75)

# --------------------------------------------------
# 1. Resolve project root
# --------------------------------------------------

root = Path.cwd().resolve()

while not (root / "results").is_dir():

    if root == root.parent:
        raise FileNotFoundError(
            "Cannot locate the project results directory."
        )

    root = root.parent

print("\nProject root:", root)

# --------------------------------------------------
# 2. Locate original Figure 3 plotting cell
# --------------------------------------------------

notebook_path = (
    root / "notebooks"
    / "02_Manuscript_Figures_Tables_clean.ipynb"
)

assert notebook_path.is_file(), notebook_path

notebook = nbformat.read(
    notebook_path,
    as_version=4
)

matching_cells = [
    (index, cell.source)
    for index, cell in enumerate(notebook.cells)
    if cell.cell_type == "code"
    and "Cell 32: CORRECTED FIGURE 3" in cell.source
    and "Selected candidates by family and species"
        in cell.source
]

assert len(matching_cells) == 1, (
    f"Expected one original Figure 3 plotting cell; "
    f"found {len(matching_cells)}."
)

original_index, original_code = matching_cells[0]

print("\nOriginal notebook:", notebook_path.name)
print("Original cell index:", original_index)

# --------------------------------------------------
# 3. Protect original source files
# --------------------------------------------------

def file_sha256(path):

    digest = hashlib.sha256()

    with path.open("rb") as handle:

        for block in iter(
            lambda: handle.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()


original_figure_dir = (
    root / "results/manuscript/figures/main"
)

original_manifest_dir = (
    root / "results/manuscript/manifests"
)

original_caption_dir = (
    root / "results/manuscript/captions"
)

protected_files = [
    notebook_path,

    root / "results/tables"
    / "comparative_immune_domain_consolidated_inventory_v3.csv",

    root / "results/manuscript/tables/main"
    / "Table_3_Comparative_Immune_Related_Families.csv",

    root / "results/manuscript/tables/supplementary"
    / "Table_S5_Complete_Comparative_Immune_Family_Matrix.csv",
]

protected_files.extend(
    original_figure_dir.glob("Figure_3*")
)

protected_files.extend(
    original_manifest_dir.glob("Figure_3*")
)

protected_files.extend(
    original_caption_dir.glob("Figure_3*")
)

protected_files = sorted(set(protected_files))

for path in protected_files:
    assert path.is_file(), path

original_hashes = {
    path: file_sha256(path)
    for path in protected_files
}

print("\nProtected original files:", len(protected_files))

# --------------------------------------------------
# 4. Establish separate revision output directories
# --------------------------------------------------

revision_dir = (
    root / "results"
    / "revision_validation"
    / "original_figure_refinements"
    / "Figure_3"
)

revision_figure_dir = revision_dir / "figures"
revision_manifest_dir = revision_dir / "manifests"
revision_caption_dir = revision_dir / "captions"

for directory in [
    revision_figure_dir,
    revision_manifest_dir,
    revision_caption_dir,
]:
    directory.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 5. Apply controlled changes to original code
# --------------------------------------------------

revised_code = original_code

changes = []


def replace_exact(old, new, description):

    global revised_code

    occurrences = revised_code.count(old)

    assert occurrences == 1, (
        f"Expected one occurrence for: {description}\n"
        f"Found: {occurrences}"
    )

    revised_code = revised_code.replace(
        old,
        new,
        1,
    )

    changes.append({
        "change": description,
        "status": "APPLIED",
    })


# Redirect outputs without changing input paths.

replace_exact(
    'figure_dir = results_dir / "manuscript/figures/main"',
    f"figure_dir = Path({str(revision_figure_dir)!r})",
    "Redirect revised figure exports",
)

replace_exact(
    'manifest_dir = results_dir / "manuscript/manifests"',
    f"manifest_dir = Path({str(revision_manifest_dir)!r})",
    "Redirect revised validation manifests",
)

replace_exact(
    'caption_dir = results_dir / "manuscript/captions"',
    f"caption_dir = Path({str(revision_caption_dir)!r})",
    "Redirect revised caption",
)

# --------------------------------------------------
# 6. Improve figure dimensions and panel positions
# --------------------------------------------------

replace_exact(
    "figsize=(17.0, 13.2)",
    "figsize=(13.0, 11.5)",
    "Reduce oversized figure canvas",
)

replace_exact(
    """ax = fig.add_axes([
    0.49,
    0.19,
    0.30,
    0.64,
])""",
    """ax = fig.add_axes([
    0.35,
    0.16,
    0.43,
    0.73,
])""",
    "Reduce left margin and widen heatmap",
)

replace_exact(
    """ax_summary = fig.add_axes([
    0.815,
    0.19,
    0.13,
    0.64,
], sharey=ax)""",
    """ax_summary = fig.add_axes([
    0.805,
    0.16,
    0.17,
    0.73,
], sharey=ax)""",
    "Widen summary panel and preserve row alignment",
)

# --------------------------------------------------
# 7. Improve family-label readability
# --------------------------------------------------

replace_exact(
    "width=52,",
    "width=45,",
    "Wrap long family labels more efficiently",
)

replace_exact(
    """ax.set_yticklabels(
    family_labels,
    fontsize=8.5,
)""",
    """ax.set_yticklabels(
    family_labels,
    fontsize=10.5,
)""",
    "Increase protein-family label font size",
)

replace_exact(
    """    fontsize=9,
    fontstyle="italic",
)""",
    """    fontsize=11,
    fontstyle="italic",
)""",
    "Increase italic species-label font size",
)

# Increase numerical labels in both analytical panels.

old_annotation = """            fontsize=9,
            fontweight=("""

new_annotation = """            fontsize=11,
            fontweight=("""

assert revised_code.count(old_annotation) == 2

revised_code = revised_code.replace(
    old_annotation,
    new_annotation,
)

changes.append({
    "change": "Increase numerical labels in both panels",
    "status": "APPLIED",
})

replace_exact(
    """        "Domain-\\nsupported",
    ],
    fontsize=9,""",
    """        "Domain-\\nsupported",
    ],
    fontsize=11,""",
    "Increase family-summary column-label font size",
)

# --------------------------------------------------
# 8. Revise panel headings
# --------------------------------------------------

replace_exact(
    """    0.49,
    0.915,
    "A  Selected candidates by family and species",""",
    """    0.35,
    0.965,
    "A  Consolidated records by family and species",""",
    "Revise Panel A position and terminology",
)

replace_exact(
    """    0.815,
    0.915,
    "B  Family-level summary",""",
    """    0.805,
    0.965,
    "B  Family-level summary",""",
    "Align Panel B heading with summary panel",
)

# --------------------------------------------------
# 9. Improve colorbar placement and terminology
# --------------------------------------------------

replace_exact(
    """colorbar_ax = fig.add_axes([
    0.55,
    0.105,
    0.31,
    0.016,
])""",
    """colorbar_ax = fig.add_axes([
    0.40,
    0.085,
    0.34,
    0.018,
])""",
    "Reposition colorbar beneath heatmap",
)

replace_exact(
    """colorbar.ax.tick_params(
    labelsize=8,""",
    """colorbar.ax.tick_params(
    labelsize=10,""",
    "Increase colorbar tick-label font size",
)

replace_exact(
    """    "Selected candidate records per family and species",
    fontsize=9,""",
    """    "Consolidated records per family and species",
    fontsize=11,""",
    "Revise colorbar terminology and font size",
)

# --------------------------------------------------
# 10. Revise interpretive note
# --------------------------------------------------

replace_exact(
    """    0.49,
    0.035,
    "Note: A zero indicates no selected candidate "
    "assigned to that family in this inventory; "
    "it does not establish gene absence or loss.",
    ha="left",
    va="center",
    fontsize=8.5,""",
    """    0.50,
    0.018,
    "Note: A zero indicates no candidate record "
    "assigned to the corresponding family and species "
    "in the consolidated inventory;\\n"
    "it does not establish gene absence or "
    "evolutionary loss.",
    ha="center",
    va="center",
    fontsize=9.5,""",
    "Revise and center scientific interpretive note",
)

# --------------------------------------------------
# 11. Improve export settings
# --------------------------------------------------

replace_exact(
    """fig.savefig(
    pdf_file,
    format="pdf",
    dpi=300,
    facecolor="white",
)""",
    """fig.savefig(
    pdf_file,
    format="pdf",
    dpi=300,
    facecolor="white",
    bbox_inches="tight",
    pad_inches=0.12,
)""",
    "Export tightly cropped vector PDF",
)

replace_exact(
    """fig.savefig(
    png_file,
    format="png",
    dpi=300,
    facecolor="white",
)""",
    """fig.savefig(
    png_file,
    format="png",
    dpi=300,
    facecolor="white",
    bbox_inches="tight",
    pad_inches=0.12,
)""",
    "Export tightly cropped 300-dpi PNG",
)

# --------------------------------------------------
# 12. Replace manuscript caption
# --------------------------------------------------

new_caption_body = (
    "(A) Heatmap of 24 putative protein families "
    "represented by consolidated analysis records "
    "in at least three of the four species. Each "
    "cell shows the number of consolidated analysis "
    "records assigned to the indicated family and "
    "species. Families are ordered by decreasing "
    "total record counts. Family labels retain "
    "domain-support qualifiers and catalytic-residue "
    "annotations. (B) Total consolidated analysis "
    "records per family and the subset with targeted "
    "domain-supported family curation. The displayed "
    "families contain 213 of 231 consolidated records "
    "and 22 of 30 domain-supported records. The "
    "remaining 12 families contain 18 records, "
    "including eight with targeted domain-supported "
    "curation, and are documented in Table S3. "
    "These counts describe the consolidated candidate "
    "inventory rather than exhaustive gene-family "
    "repertoires. A zero indicates that no candidate "
    "record was assigned to the corresponding family "
    "and species within the consolidated inventory, "
    "rather than confirmed gene absence or "
    "evolutionary loss. Targeted domain-supported "
    "curation does not establish experimentally "
    "validated immune function."
)

caption_start = revised_code.index(
    "caption_body = ("
)

caption_end = revised_code.index(
    "caption_file.write_text(",
    caption_start,
)

old_caption_block = revised_code[
    caption_start:caption_end
]

replace_exact(
    old_caption_block,
    f"caption_body = {new_caption_body!r}\n\n",
    "Update manuscript caption and Table S3 reference",
)

# IMPORTANT:
# Preserve the archived Table_S5 CSV source filename.
# Only its manuscript cross-reference changes to S3.

# --------------------------------------------------
# 13. Save revised plotting code for reproducibility
# --------------------------------------------------

revised_code_path = (
    revision_dir
    / "Figure_3_revised_plotting_code.py"
)

revised_code_path.write_text(
    revised_code,
    encoding="utf-8",
)

changes_df = pd.DataFrame(changes)

changes_path = (
    revision_manifest_dir
    / "Figure_3_layout_change_log.csv"
)

changes_df.to_csv(
    changes_path,
    index=False,
)

print("\nCONTROLLED REFINEMENTS")
print("-" * 75)

print(changes_df.to_string(index=False))

# --------------------------------------------------
# 14. Execute revised original plotting code
# --------------------------------------------------

print("\n" + "=" * 75)
print("EXECUTING REVISED FIGURE 3 PLOTTING CODE")
print("=" * 75)

execution_namespace = {
    "__name__": "__main__",
}

with plt.rc_context():

    exec(
        compile(
            revised_code,
            str(revised_code_path),
            "exec",
        ),
        execution_namespace,
    )

# --------------------------------------------------
# 15. Verify original source integrity
# --------------------------------------------------

integrity_records = []

for path, previous_hash in original_hashes.items():

    current_hash = file_sha256(path)

    integrity_records.append({
        "file": str(path.relative_to(root)),
        "original_sha256": previous_hash,
        "current_sha256": current_hash,
        "unchanged": current_hash == previous_hash,
    })

integrity = pd.DataFrame(integrity_records)

assert integrity["unchanged"].all(), (
    "One or more protected original files changed."
)

integrity_path = (
    revision_manifest_dir
    / "Figure_3_original_source_integrity.csv"
)

integrity.to_csv(
    integrity_path,
    index=False,
)

# --------------------------------------------------
# 16. Verify plotting data remain identical
# --------------------------------------------------

original_plot_data_path = (
    original_manifest_dir
    / "Figure_3_plotting_data.csv"
)

revised_plot_data_path = (
    revision_manifest_dir
    / "Figure_3_plotting_data.csv"
)

assert original_plot_data_path.is_file()
assert revised_plot_data_path.is_file()

original_plot_data = pd.read_csv(
    original_plot_data_path
)

revised_plot_data = pd.read_csv(
    revised_plot_data_path
)

pd.testing.assert_frame_equal(
    original_plot_data,
    revised_plot_data,
    check_dtype=False,
    check_exact=True,
)

assert len(revised_plot_data) == 24

assert revised_plot_data[
    "total_analysis_records"
].sum() == 213

assert revised_plot_data[
    "total_domain_supported_records"
].sum() == 22

# --------------------------------------------------
# 17. Verify revised publication exports
# --------------------------------------------------

figure_stem = (
    "Figure_3_Comparative_Immune_Related_"
    "Family_Composition"
)

pdf_path = (
    revision_figure_dir
    / f"{figure_stem}.pdf"
)

png_path = (
    revision_figure_dir
    / f"{figure_stem}.png"
)

assert pdf_path.is_file()
assert png_path.is_file()

with pdf_path.open("rb") as handle:
    assert handle.read(5) == b"%PDF-"

with Image.open(png_path) as image:

    image.verify()

with Image.open(png_path) as image:

    width, height = image.size

    dpi = image.info.get("dpi", (0, 0))

    assert abs(dpi[0] - 300) < 1
    assert abs(dpi[1] - 300) < 1

    extrema = image.convert("RGB").getextrema()

    assert any(
        low != high
        for low, high in extrema
    )

# --------------------------------------------------
# 18. Verify revised caption
# --------------------------------------------------

revised_caption_path = (
    revision_caption_dir
    / "Figure_3_caption.txt"
)

caption_text = revised_caption_path.read_text(
    encoding="utf-8"
)

assert "Table S3" in caption_text
assert "Table S5" not in caption_text
assert "213 of 231" in caption_text
assert "22 of 30" in caption_text

# --------------------------------------------------
# 19. Export revision manifest
# --------------------------------------------------

revision_manifest = pd.DataFrame([
    {
        "filename": path.name,
        "relative_path": str(
            path.relative_to(root)
        ),
        "size_bytes": path.stat().st_size,
        "sha256": file_sha256(path),
    }
    for path in sorted(revision_dir.rglob("*"))
    if path.is_file()
    and path.name != "Figure_3_revision_manifest.csv"
])

revision_manifest.to_csv(
    revision_manifest_dir
    / "Figure_3_revision_manifest.csv",
    index=False,
)

# --------------------------------------------------
# 20. Final validation report
# --------------------------------------------------

print("\n" + "=" * 75)
print("FIGURE 3 REFINEMENT: FINAL VALIDATION")
print("=" * 75)

print("\nSCIENTIFIC DATA")
print("-" * 75)

print("Displayed protein families: 24")
print("Displayed consolidated records: 213")
print("Displayed domain-supported records: 22")
print("Original family ordering preserved: PASS")
print("Original plotting data identical: PASS")
print("Original source reconciliation: PASS")

print("\nSOURCE INTEGRITY")
print("-" * 75)

print("Protected files:", len(integrity))
print(
    "Modified original files:",
    int((~integrity["unchanged"]).sum())
)

print("\nPUBLICATION EXPORTS")
print("-" * 75)

print("PNG dimensions:", f"{width} x {height}")
print("PNG resolution:", dpi)
print("PNG integrity: PASS")
print("PDF integrity: PASS")

print("\nCAPTION")
print("-" * 75)

print("Revised Table S3 reference: PASS")
print("Original numerical values preserved: PASS")

print("\nOUTPUT DIRECTORY")
print("-" * 75)

print(revision_dir.relative_to(root))

print("\nRevised PNG:", png_path.name)
print("Revised PDF:", pdf_path.name)

print("\nManual visual inspection: PENDING")

print(
    "\nCell 135B completed successfully."
)
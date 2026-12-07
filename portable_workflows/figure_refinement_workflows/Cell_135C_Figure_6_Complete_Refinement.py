# ==========================================================
# Cell 135C - Refine and Export Publication-Quality Figure 6
# ==========================================================

from pathlib import Path
import hashlib
import re
import ast
import nbformat

import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
from matplotlib.text import Text
from unittest.mock import patch
from PIL import Image
from IPython.display import display

print("=" * 75)
print("CELL 135C: PUBLICATION-QUALITY FIGURE 6 REFINEMENT")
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

results_dir = root / "results"

print("\nProject root:", root)

# --------------------------------------------------
# 2. Locate original Figure 6 plotting cell
# --------------------------------------------------

preferred_notebooks = [
    root / "notebooks"
    / "02_Manuscript_Figures_Tables_clean.ipynb",

    root / "notebooks"
    / "Manuscript_Figures_Tables_Assembly.ipynb",
]

matches = []

for notebook_path in preferred_notebooks:

    if not notebook_path.is_file():
        continue

    notebook = nbformat.read(
        notebook_path,
        as_version=4,
    )

    for index, cell in enumerate(notebook.cells):

        if cell.cell_type != "code":
            continue

        source = cell.source

        if "CELL 135C:" in source:
            continue

        source_lower = source.lower()

        required_terms = [
            "composite annotation",
            "og0000186",
            "savefig",
        ]

        if all(
            term in source_lower
            for term in required_terms
        ):

            matches.append({
                "notebook": notebook_path,
                "cell_index": index,
                "source": source,
            })

    # Prefer the clean manuscript notebook.
    if matches:
        break

assert len(matches) == 1, (
    f"Expected one original Figure 6 plotting cell; "
    f"found {len(matches)}.\n"
    "Review the matching cells before proceeding."
)

original_match = matches[0]

notebook_path = original_match["notebook"]
original_index = original_match["cell_index"]
original_code = original_match["source"]

print("\nORIGINAL PLOTTING CELL")
print("-" * 75)

print("Notebook:", notebook_path.relative_to(root))
print("Cell index:", original_index)
print("Source length:", len(original_code))

# --------------------------------------------------
# 3. Define SHA-256 verification function
# --------------------------------------------------

def file_sha256(path):

    digest = hashlib.sha256()

    with Path(path).open("rb") as handle:

        for block in iter(
            lambda: handle.read(1024 * 1024),
            b"",
        ):
            digest.update(block)

    return digest.hexdigest()


# --------------------------------------------------
# 4. Protect existing original analytical files
# --------------------------------------------------

protected_directories = [
    results_dir / "tables",
    results_dir / "manuscript/figures",
    results_dir / "manuscript/tables",
    results_dir / "manuscript/captions",
    results_dir / "manuscript/manifests",
]

protected_files = {notebook_path}

for directory in protected_directories:

    if directory.is_dir():

        protected_files.update(
            path
            for path in directory.rglob("*")
            if path.is_file()
        )

protected_files = sorted(protected_files)

original_hashes = {
    path: file_sha256(path)
    for path in protected_files
}

print("\nSOURCE PROTECTION")
print("-" * 75)

print("Protected original files:", len(protected_files))

# --------------------------------------------------
# 5. Establish separate revision directories
# --------------------------------------------------

revision_dir = (
    results_dir
    / "revision_validation"
    / "original_figure_refinements"
    / "Figure_6"
)

revision_figure_dir = revision_dir / "figures"
revision_caption_dir = revision_dir / "captions"
revision_manifest_dir = revision_dir / "manifests"

for directory in [
    revision_dir,
    revision_figure_dir,
    revision_caption_dir,
    revision_manifest_dir,
]:

    directory.mkdir(
        parents=True,
        exist_ok=True,
    )

print("\nRevision output directory:")
print(revision_dir.relative_to(root))

# --------------------------------------------------
# 6. Prepare revised manuscript caption
# --------------------------------------------------

caption_text = (
    "Figure 6. Comparative Pfam protein-domain "
    "architectures of orthogroup OG0000186 across "
    "four bee species. "
    "(A) Original annotated protein models for seven "
    "OG0000186 members from Megachile rotundata, "
    "Apis mellifera, Bombus terrestris, and "
    "Bombus impatiens. Protein backbones and detected "
    "Pfam domains are shown on a common amino-acid "
    "scale. PF00270 denotes the DEAD/DEAH-box helicase "
    "domain; PF00271 denotes the helicase C-terminal "
    "domain; and PF00079 denotes the serpin domain. "
    "The M. rotundata gene-Fancm annotation encodes "
    "a 2,134-amino-acid protein containing two "
    "helicase-associated domains and two serpin "
    "domains. The other three species have separately "
    "annotated FANCM-like and serpin-domain proteins "
    "within this orthogroup. "
    "(B) Enlarged view of the original M. rotundata "
    "protein XP_076391800.1. Its PF00270, PF00271, "
    "and two PF00079 domains occupy amino-acid "
    "positions 36–197, 378–498, 1,365–1,730, "
    "and 1,771–2,133, respectively. "
    "The dashed marker indicates the approximate "
    "protein position corresponding to a noncanonical "
    "AA–AG splice junction associated with a "
    "1,996-bp intron in the original annotated gene "
    "model. The annotation has been flagged for "
    "further gene-model evaluation; the computational "
    "evidence does not establish a confirmed gene "
    "fusion, corrected gene model, or experimentally "
    "validated immune function. Provisional alternative "
    "coding architectures are not plotted. Additional "
    "domain and gene-model analyses are provided "
    "in Table S6."
)

# --------------------------------------------------
# 7. Redirect original plotting-cell output paths
# --------------------------------------------------

revised_code = original_code

changes = []

output_directories = {
    "figure_dir": revision_figure_dir,
    "caption_dir": revision_caption_dir,
    "manifest_dir": revision_manifest_dir,
}

for variable, destination in output_directories.items():

    pattern = (
        rf"(?m)^([ \t]*)"
        rf"{re.escape(variable)}[ \t]*="
        rf"[^\n]+$"
    )

    occurrences = list(
        re.finditer(pattern, revised_code)
    )

    assert len(occurrences) == 1, (
        f"Cannot safely redirect {variable}: "
        f"found {len(occurrences)} assignments."
    )

    replacement = (
        f"{variable} = Path({str(destination)!r})"
    )

    revised_code = re.sub(
        pattern,
        lambda match: (
            match.group(1) + replacement
        ),
        revised_code,
        count=1,
    )

    changes.append({
        "component": variable,
        "modification": "Redirected revision output",
        "status": "APPLIED",
    })

# --------------------------------------------------
# 8. Inspect revised code before execution
# --------------------------------------------------

# Confirm that the redirected plotting code is
# syntactically valid Python.

ast.parse(revised_code)

# Preserve the original plotting cell and the
# redirected version for reproducibility.

original_code_path = (
    revision_dir
    / "Figure_6_original_plotting_code.py"
)

revised_code_path = (
    revision_dir
    / "Figure_6_redirected_plotting_code.py"
)

original_code_path.write_text(
    original_code,
    encoding="utf-8",
)

revised_code_path.write_text(
    revised_code,
    encoding="utf-8",
)

print("\nOriginal and redirected plotting code saved.")

# --------------------------------------------------
# 9. Define revised Panel B heading
# --------------------------------------------------

new_panel_b_title = (
    r"B  Enlarged $\it{M.\ rotundata}$ "
    r"gene-Fancm annotation"
)

heading_changes = []
export_records = []

original_savefig = Figure.savefig

# ==========================================================
# Cell 135C - Updated Section 10
# Refine Figure 6 and Enforce Solid Black Typography
# ==========================================================

def refined_figure6_savefig(
    figure,
    filename,
    *args,
    **kwargs,
):

    destination = Path(filename).resolve()

    # Prevent figure exports outside the dedicated
    # Figure 6 revision directory.

    if not destination.is_relative_to(
        revision_figure_dir.resolve()
    ):

        raise RuntimeError(
            "Unexpected figure export destination:\n"
            f"{destination}"
        )

    # --------------------------------------------------
    # 10A. Correct Panel B heading
    # --------------------------------------------------

    for text_object in figure.findobj(match=Text):

        old_text = text_object.get_text()

        normalized = old_text.lower()

        if (
            "enlarged" in normalized
            and "composite annotation" in normalized
        ):

            text_object.set_text(
                new_panel_b_title
            )

            heading_changes.append({
                "original_heading": old_text,
                "revised_heading": new_panel_b_title,
            })

    assert any(
        "gene-Fancm annotation"
        in text_object.get_text()
        and "Enlarged"
        in text_object.get_text()
        for text_object in figure.findobj(
            match=Text
        )
    ), "Revised Panel B heading was not found."

    # --------------------------------------------------
    # 10B. Set default typography colors to solid black
    # --------------------------------------------------

    plt.rcParams.update({
        "text.color": "#000000",
        "axes.labelcolor": "#000000",
        "axes.titlecolor": "#000000",
        "xtick.color": "#000000",
        "ytick.color": "#000000",
        "legend.labelcolor": "#000000",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })

    # Ensure all tick labels and other dynamically
    # generated text objects have been initialized.

    figure.canvas.draw()

    # --------------------------------------------------
    # 10C. Force ALL existing text objects to black
    # --------------------------------------------------

    text_count = 0

    for text_object in figure.findobj(match=Text):

        text_object.set_color("#000000")
        text_object.set_alpha(1.0)

        if text_object.get_text().strip():
            text_count += 1

    # --------------------------------------------------
    # 10D. Explicitly standardize axes typography
    # --------------------------------------------------

    for ax in figure.axes:

        ax.title.set_color("#000000")
        ax.title.set_alpha(1.0)

        ax.xaxis.label.set_color("#000000")
        ax.yaxis.label.set_color("#000000")

        ax.xaxis.label.set_alpha(1.0)
        ax.yaxis.label.set_alpha(1.0)

        # Tick labels only; preserve existing tick
        # mark colors and graphical elements.

        ax.tick_params(
            axis="both",
            which="both",
            labelcolor="#000000",
        )

        for label in (
            ax.get_xticklabels()
            + ax.get_yticklabels()
        ):

            label.set_color("#000000")
            label.set_alpha(1.0)

        # Standardize numerical offset labels.

        ax.xaxis.get_offset_text().set_color(
            "#000000"
        )

        ax.yaxis.get_offset_text().set_color(
            "#000000"
        )

        # Standardize legend text.

        legend = ax.get_legend()

        if legend is not None:

            for label in legend.get_texts():

                label.set_color("#000000")
                label.set_alpha(1.0)

            legend.get_title().set_color(
                "#000000"
            )

            legend.get_title().set_alpha(1.0)

    # --------------------------------------------------
    # 10E. Final typography verification
    # --------------------------------------------------

    from matplotlib.colors import to_rgba

    figure.canvas.draw()

    visible_text_objects = [
        text_object
        for text_object in figure.findobj(match=Text)
        if text_object.get_visible()
        and text_object.get_text().strip()
    ]

    # Apply once more after drawing to include
    # dynamically generated numerical tick labels.

    for text_object in visible_text_objects:

        text_object.set_color("#000000")
        text_object.set_alpha(1.0)

    nonblack_text = [
        text_object.get_text()
        for text_object in visible_text_objects
        if to_rgba(
            text_object.get_color(),
            alpha=text_object.get_alpha(),
        ) != (0.0, 0.0, 0.0, 1.0)
    ]

    assert not nonblack_text, (
        "Nonblack or transparent text detected:\n"
        + "\n".join(nonblack_text)
    )

    print(
        "Solid black typography: PASS "
        f"({len(visible_text_objects)} text objects)"
    )

    # --------------------------------------------------
    # 10F. Publication-quality export settings
    # --------------------------------------------------

    kwargs.update({
        "dpi": 300,
        "bbox_inches": "tight",
        "pad_inches": 0.12,
        "facecolor": "white",
        "transparent": False,
    })

    destination.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    result = original_savefig(
        figure,
        destination,
        *args,
        **kwargs,
    )

    export_records.append({
        "filename": destination.name,
        "relative_path": str(
            destination.relative_to(root)
        ),
        "format": destination.suffix.lower(),
    })

    return result

# --------------------------------------------------
# 11. Execute original plotting instructions
#     with controlled publication refinements
# --------------------------------------------------

print("\n" + "=" * 75)
print("EXECUTING FIGURE 6 PLOTTING CODE")
print("=" * 75)

execution_namespace = {
    "__name__": "__main__",
    "root": root,
    "results_dir": results_dir,
    "Path": Path,
}

# Prevent the original plotting cell from writing
# files outside the dedicated revision directory
# through common pandas and pathlib export methods.

original_to_csv = pd.DataFrame.to_csv
original_to_excel = pd.DataFrame.to_excel
original_write_text = Path.write_text
original_write_bytes = Path.write_bytes


def validate_output_path(path):

    if path is None:
        return

    if not isinstance(path, (str, Path)):
        raise RuntimeError(
            "Unexpected file-like output destination."
        )

    destination = Path(path).resolve()

    if not destination.is_relative_to(
        revision_dir.resolve()
    ):

        raise RuntimeError(
            "Blocked unexpected output destination:\n"
            f"{destination}"
        )


def guarded_to_csv(
    dataframe,
    path_or_buf=None,
    *args,
    **kwargs,
):

    validate_output_path(path_or_buf)

    return original_to_csv(
        dataframe,
        path_or_buf,
        *args,
        **kwargs,
    )


def guarded_to_excel(
    dataframe,
    excel_writer,
    *args,
    **kwargs,
):

    validate_output_path(excel_writer)

    return original_to_excel(
        dataframe,
        excel_writer,
        *args,
        **kwargs,
    )


def guarded_write_text(
    path,
    *args,
    **kwargs,
):

    validate_output_path(path)

    return original_write_text(
        path,
        *args,
        **kwargs,
    )


def guarded_write_bytes(
    path,
    *args,
    **kwargs,
):

    validate_output_path(path)

    return original_write_bytes(
        path,
        *args,
        **kwargs,
    )


with plt.rc_context():

    with (
        patch.object(
            Figure,
            "savefig",
            refined_figure6_savefig,
        ),

        patch.object(
            pd.DataFrame,
            "to_csv",
            guarded_to_csv,
        ),

        patch.object(
            pd.DataFrame,
            "to_excel",
            guarded_to_excel,
        ),

        patch.object(
            Path,
            "write_text",
            guarded_write_text,
        ),

        patch.object(
            Path,
            "write_bytes",
            guarded_write_bytes,
        ),
    ):

        exec(
            compile(
                revised_code,
                str(revised_code_path),
                "exec",
            ),
            execution_namespace,
        )

# --------------------------------------------------
# 12. Verify heading modification
# --------------------------------------------------

assert len(heading_changes) >= 1, (
    "The original Panel B heading was not modified."
)

assert len(export_records) >= 2, (
    "Expected at least two publication exports."
)

heading_df = pd.DataFrame(
    heading_changes
).drop_duplicates()

heading_df.to_csv(
    revision_manifest_dir
    / "Figure_6_heading_change.csv",
    index=False,
)

print("\nPANEL B HEADING")
print("-" * 75)

print(
    heading_df.to_string(index=False)
)

# --------------------------------------------------
# 13. Export revised manuscript caption
# --------------------------------------------------

caption_path = (
    revision_caption_dir
    / "Figure_6_caption.txt"
)

caption_path.write_text(
    caption_text + "\n",
    encoding="utf-8",
)

assert "Table S6" in caption_text
assert "XP_076391800.1" in caption_text
assert "2,134" in caption_text
assert "1,996" in caption_text

# --------------------------------------------------
# 14. Verify original source integrity
# --------------------------------------------------

integrity_records = []

for path, original_hash in original_hashes.items():

    current_hash = (
        file_sha256(path)
        if path.is_file()
        else "MISSING"
    )

    integrity_records.append({
        "file": str(path.relative_to(root)),
        "original_sha256": original_hash,
        "current_sha256": current_hash,
        "unchanged": (
            current_hash == original_hash
        ),
    })

integrity = pd.DataFrame(
    integrity_records
)

integrity.to_csv(
    revision_manifest_dir
    / "Figure_6_original_source_integrity.csv",
    index=False,
)

assert integrity["unchanged"].all(), (
    "One or more protected original files changed."
)

# --------------------------------------------------
# 15. Compare available original and revised
#     analytical plotting-data tables
# --------------------------------------------------

original_manifest_dir = (
    results_dir / "manuscript/manifests"
)

comparison_records = []

for revised_csv in sorted(
    revision_manifest_dir.glob("*.csv")
):

    if not revised_csv.name.startswith(
        "Figure_6"
    ):
        continue

    # Only compare analytical data tables, not
    # captions, provenance, or validation reports.

    filename_lower = revised_csv.name.lower()

    if any(
        term in filename_lower
        for term in [
            "validation",
            "provenance",
            "integrity",
            "manifest",
            "heading_change",
            "change_log",
        ]
    ):
        continue

    original_csv = (
        original_manifest_dir
        / revised_csv.name
    )

    if not original_csv.is_file():
        continue

    original_data = pd.read_csv(
        original_csv
    )

    revised_data = pd.read_csv(
        revised_csv
    )

    pd.testing.assert_frame_equal(
        original_data,
        revised_data,
        check_dtype=False,
        check_exact=True,
    )

    comparison_records.append({
        "filename": revised_csv.name,
        "rows": len(revised_data),
        "columns": len(revised_data.columns),
        "identical": True,
    })

comparison_df = pd.DataFrame(
    comparison_records,
    columns=[
        "filename",
        "rows",
        "columns",
        "identical",
    ],
)

comparison_df.to_csv(
    revision_manifest_dir
    / "Figure_6_plotting_data_comparison.csv",
    index=False,
)

# --------------------------------------------------
# 16. Verify publication exports
# --------------------------------------------------

export_df = pd.DataFrame(
    export_records
).drop_duplicates()

png_paths = [
    root / path
    for path in export_df.loc[
        export_df["format"] == ".png",
        "relative_path",
    ]
]

pdf_paths = [
    root / path
    for path in export_df.loc[
        export_df["format"] == ".pdf",
        "relative_path",
    ]
]

assert len(png_paths) == 1, (
    f"Expected one PNG; found {len(png_paths)}."
)

assert len(pdf_paths) == 1, (
    f"Expected one PDF; found {len(pdf_paths)}."
)

png_path = png_paths[0]
pdf_path = pdf_paths[0]

assert png_path.is_file()
assert pdf_path.is_file()

with Image.open(png_path) as image:

    image.verify()

with Image.open(png_path) as image:

    width, height = image.size

    dpi = image.info.get(
        "dpi",
        (0, 0),
    )

    assert abs(dpi[0] - 300) < 1
    assert abs(dpi[1] - 300) < 1

    extrema = image.convert(
        "RGB"
    ).getextrema()

    assert any(
        low != high
        for low, high in extrema
    ), "PNG appears blank."

with pdf_path.open("rb") as handle:

    assert handle.read(5) == b"%PDF-"

# ==========================================================
# Cell 135C - Updated Section 17
# Record Controlled Refinements
# ==========================================================

changes.extend([
    {
        "component": "Panel B heading",
        "modification": (
            "Replace composite annotation terminology"
        ),
        "status": "APPLIED",
    },
    {
        "component": "External margins",
        "modification": (
            "Tight bounding box with 0.12-inch padding"
        ),
        "status": "APPLIED",
    },
    {
        "component": "Typography",
        "modification": (
            "All visible text and numerical labels "
            "standardized to solid black (#000000) "
            "with full opacity"
        ),
        "status": "VERIFIED",
    },
    {
        "component": "PNG export",
        "modification": "300-dpi publication export",
        "status": "VERIFIED",
    },
    {
        "component": "PDF export",
        "modification": "PDF publication export",
        "status": "VERIFIED",
    },
    {
        "component": "Caption",
        "modification": (
            "Revised terminology and Table S6 reference"
        ),
        "status": "APPLIED",
    },
])

pd.DataFrame(changes).to_csv(
    revision_manifest_dir
    / "Figure_6_layout_change_log.csv",
    index=False,
)

# --------------------------------------------------
# 18. Export revision SHA-256 manifest
# --------------------------------------------------

manifest_path = (
    revision_manifest_dir
    / "Figure_6_revision_manifest.csv"
)

manifest_records = []

for path in sorted(
    revision_dir.rglob("*")
):

    if not path.is_file():
        continue

    if path == manifest_path:
        continue

    manifest_records.append({
        "filename": path.name,
        "relative_path": str(
            path.relative_to(root)
        ),
        "size_bytes": path.stat().st_size,
        "sha256": file_sha256(path),
    })

revision_manifest = pd.DataFrame(
    manifest_records
)

revision_manifest.to_csv(
    manifest_path,
    index=False,
)

# --------------------------------------------------
# 19. Final validation report
# --------------------------------------------------

print("\n" + "=" * 75)
print("FIGURE 6 REFINEMENT: FINAL VALIDATION")
print("=" * 75)

print("\nEDITORIAL REFINEMENTS")
print("-" * 75)

print("Panel B heading corrected: PASS")
print("External margins refined: PASS")
print("Revised caption exported: PASS")
print("Table S6 reference included: PASS")

print("\nSOURCE INTEGRITY")
print("-" * 75)

print("Protected original files:", len(integrity))

print(
    "Modified original files:",
    int((~integrity["unchanged"]).sum()),
)

print("Protected source integrity: PASS")

print("\nANALYTICAL DATA COMPARISON")
print("-" * 75)

print(
    "Comparable plotting-data tables:",
    len(comparison_df),
)

if len(comparison_df) > 0:

    print(
        comparison_df.to_string(index=False)
    )

    print("Plotting-data equality: PASS")

else:

    print(
        "Plotting-data equality: NOT INDEPENDENTLY TESTED"
    )

    print(
        "No matching original and revised "
        "analytical CSV exports were found."
    )

print("\nPUBLICATION EXPORTS")
print("-" * 75)

print("PNG dimensions:", f"{width} x {height}")
print("PNG resolution:", dpi)
print("PNG integrity: PASS")
print("PDF header verification: PASS")

print("\nOUTPUT FILES")
print("-" * 75)

print("PNG:", png_path.relative_to(root))
print("PDF:", pdf_path.relative_to(root))
print("Caption:", caption_path.relative_to(root))

print(
    "Revision manifest entries:",
    len(revision_manifest),
)

print("\nManual visual inspection: PENDING")

print("\nCell 135C completed successfully.")

# --------------------------------------------------
# 20. Display revised Figure 6
# --------------------------------------------------

with Image.open(png_path) as image:

    preview = image.copy()

preview.thumbnail(
    (1600, 1200),
    Image.Resampling.LANCZOS,
)

display(preview)
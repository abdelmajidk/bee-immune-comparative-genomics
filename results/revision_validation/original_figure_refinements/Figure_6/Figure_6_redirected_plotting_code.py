# ================================================================
# Manuscript Assembly — Cell 39
# Main Figure 6: OG0000186 Original Protein Architectures
# ================================================================

from pathlib import Path
import hashlib
import textwrap

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
from matplotlib.lines import Line2D

print("=" * 78)
print("MANUSCRIPT ASSEMBLY CELL 39: MAIN FIGURE 6")
print("=" * 78)

# ------------------------------------------------
# 1. Paths
# ------------------------------------------------

root = Path.cwd()
if not (root / "results").is_dir():
    root = root.parent

assert (root / "results").is_dir(), "Project results directory not found."

results = root / "results"
domain_dir = results / "orthology/immune_domain_validation"

main_path = (
    results / "manuscript/tables/main"
    / "Table_5_OG0000186_Original_Protein_Domain_Architecture.csv"
)

s11_path = (
    results / "manuscript/tables/supplementary"
    / "Table_S11_OG0000186_Protein_Domain_Architecture.csv"
)

s12_path = (
    results / "manuscript/tables/supplementary"
    / "Table_S12_OG0000186_Genomic_Review_and_Provisional_Split.csv"
)

hits_path = domain_dir / "OG0000186_pfam_all_domain_hits.csv"
model_path = domain_dir / "OG0000186_genomic_gene_model_comparison.csv"
splice_path = domain_dir / "OG0000186_Mrotundata_Fancm_all_splice_sites.csv"
translation_path = domain_dir / "OG0000186_Fancm_genomic_translation_validation.csv"
landmarks_path = domain_dir / "OG0000186_Fancm_architecture_landmarks.csv"

sources = {
    "main_table_5": main_path,
    "supplementary_table_s11": s11_path,
    "supplementary_table_s12": s12_path,
    "original_pfam_hits": hits_path,
    "original_gene_model_comparison": model_path,
    "original_splice_sites": splice_path,
    "original_translation_validation": translation_path,
    "original_architecture_landmarks": landmarks_path,
}

for label, path in sources.items():
    assert path.is_file(), f"Missing {label}: {path}"

figure_dir = Path('/Users/abdelmajidkassem/02_FSU_Research_Projects/03_BDSRG_Kassem_Projects/11-Leafcutting_Bee_Comp_Genomics/results/revision_validation/original_figure_refinements/Figure_6/figures')
manifest_dir = Path('/Users/abdelmajidkassem/02_FSU_Research_Projects/03_BDSRG_Kassem_Projects/11-Leafcutting_Bee_Comp_Genomics/results/revision_validation/original_figure_refinements/Figure_6/manifests')
caption_dir = Path('/Users/abdelmajidkassem/02_FSU_Research_Projects/03_BDSRG_Kassem_Projects/11-Leafcutting_Bee_Comp_Genomics/results/revision_validation/original_figure_refinements/Figure_6/captions')

for directory in (figure_dir, manifest_dir, caption_dir):
    directory.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------
# 2. Load source data
# ------------------------------------------------

main = pd.read_csv(main_path)
s11 = pd.read_csv(s11_path)
s12 = pd.read_csv(s12_path)
hits = pd.read_csv(hits_path)
models = pd.read_csv(model_path)
splices = pd.read_csv(splice_path)
translation = pd.read_csv(translation_path)
landmarks = pd.read_csv(landmarks_path)

assert len(main) == len(s11) == len(models) == 7
assert len(hits) == 15

species_order = [
    "Megachile_rotundata",
    "Apis_mellifera",
    "Bombus_terrestris",
    "Bombus_impatiens",
]

species_display = {
    "Megachile_rotundata": "M. rotundata",
    "Apis_mellifera": "A. mellifera",
    "Bombus_terrestris": "B. terrestris",
    "Bombus_impatiens": "B. impatiens",
}

gene_order = [
    ("Megachile_rotundata", "gene-Fancm"),
    ("Apis_mellifera", "gene-LOC409579"),
    ("Apis_mellifera", "gene-LOC726320"),
    ("Bombus_terrestris", "gene-LOC100643999"),
    ("Bombus_terrestris", "gene-LOC100644115"),
    ("Bombus_impatiens", "gene-LOC100743989"),
    ("Bombus_impatiens", "gene-LOC100741510"),
]

expected_lengths = {
    ("Megachile_rotundata", "gene-Fancm"): 2134,
    ("Apis_mellifera", "gene-LOC409579"): 1327,
    ("Apis_mellifera", "gene-LOC726320"): 442,
    ("Bombus_terrestris", "gene-LOC100643999"): 1333,
    ("Bombus_terrestris", "gene-LOC100644115"): 848,
    ("Bombus_impatiens", "gene-LOC100743989"): 1330,
    ("Bombus_impatiens", "gene-LOC100741510"): 849,
}

assert set(zip(models["species"], models["gene_id"])) == set(gene_order)
assert set(zip(s11["species"], s11["gene_id"])) == set(gene_order)

# ------------------------------------------------
# 3. Parse original Pfam hits
# ------------------------------------------------

required_hits = {
    "protein_accession",
    "sequence_length",
    "signature_accession",
    "start",
    "end",
}

assert required_hits.issubset(hits.columns)

hits = hits.copy()

hits["species"] = (
    hits["protein_accession"].astype(str).str.split("|", regex=False).str[1]
)
hits["gene_id"] = (
    hits["protein_accession"].astype(str).str.split("|", regex=False).str[2]
)

for column in ("sequence_length", "start", "end"):
    hits[column] = pd.to_numeric(hits[column], errors="raise").astype(int)

assert set(hits["signature_accession"]) == {
    "PF00270", "PF00271", "PF00079"
}

assert set(zip(hits["species"], hits["gene_id"])) == set(gene_order)

assert (hits["start"] >= 1).all()
assert (hits["end"] >= hits["start"]).all()
assert (hits["end"] <= hits["sequence_length"]).all()

for key, expected in expected_lengths.items():
    subset = hits.loc[
        hits["species"].eq(key[0]) &
        hits["gene_id"].eq(key[1])
    ]
    assert subset["sequence_length"].nunique() == 1
    assert int(subset["sequence_length"].iloc[0]) == expected

# Confirm domain signatures against Main Table 5 and S11.
for species, gene_id in gene_order:
    observed = set(
        hits.loc[
            hits["species"].eq(species) &
            hits["gene_id"].eq(gene_id),
            "signature_accession"
        ]
    )

    main_row = main.loc[
        main["Species"].eq(species) &
        main["Annotated gene ID"].eq(gene_id)
    ]
    assert len(main_row) == 1

    table_domains = set(
        str(main_row.iloc[0]["Detected Pfam domains"]).split(";")
    )
    assert observed == table_domains

    s11_row = s11.loc[
        s11["species"].eq(species) &
        s11["gene_id"].eq(gene_id)
    ]
    assert len(s11_row) == 1

    s11_domains = set(
        str(s11_row.iloc[0]["pfam_domains"]).split(";")
    )
    assert observed == s11_domains

# Verify all 15 hits are unique.
assert not hits.duplicated(
    ["species", "gene_id", "signature_accession", "start", "end"]
).any()

print("\n1. SOURCE RECONCILIATION")
print("-" * 78)
print("Original protein records:", len(gene_order))
print("Pfam domain hits:", len(hits))
print("Main Table 5: PASS")
print("Supplementary Table S11: PASS")
print("All domain positions within protein lengths: PASS")

# ------------------------------------------------
# 4. Verify composite model and splice evidence
# ------------------------------------------------

m_key = ("Megachile_rotundata", "gene-Fancm")

m_hits = hits.loc[
    hits["species"].eq(m_key[0]) &
    hits["gene_id"].eq(m_key[1])
].sort_values("start")

m_domains = [
    (str(row.signature_accession), int(row.start), int(row.end))
    for row in m_hits.itertuples(index=False)
]

expected_m_domains = [
    ("PF00270", 36, 197),
    ("PF00271", 378, 498),
    ("PF00079", 1365, 1730),
    ("PF00079", 1771, 2133),
]

assert m_domains == expected_m_domains

assert len(translation) == 1
t = translation.iloc[0]

assert int(t["reference_length_aa"]) == 2134
assert int(t["translated_length_aa"]) == 2134
assert str(t["exact_reference_match"]).lower() == "true"
assert int(t["internal_stop_count"]) == 0
assert int(t["transition_intron_length_bp"]) == 1996
assert str(t["splice_donor"]) == "AA"
assert str(t["splice_acceptor"]) == "AG"

splice_counts = splices["splice_pair"].value_counts()

assert int(splice_counts.get("GT-AG", 0)) == 24
assert int(splice_counts.get("AA-AG", 0)) == 1

transition_row = splices.loc[splices["splice_pair"].eq("AA-AG")]
assert len(transition_row) == 1

transition_aa = float(
    transition_row.iloc[0]["junction_after_aa_approx"]
)

assert 1315 <= transition_aa <= 1318

# Domain landmarks are an independent coordinate cross-check.
landmark_lookup = landmarks.set_index("landmark")

for name, expected in {
    "FANCM_alignment_end": 1309,
    "First_serpin_domain_start": 1365,
    "First_serpin_domain_end": 1730,
    "Second_serpin_domain_start": 1771,
}.items():
    assert int(
        landmark_lookup.loc[name, "amino_acid_position"]
    ) == expected

print("\n2. COMPOSITE PROTEIN REVIEW")
print("-" * 78)
print("M. rotundata protein: XP_076391800.1")
print("Original protein length: 2134 aa")
print("Original Pfam domain coordinates:", m_domains)
print("Canonical GT–AG junctions: 24")
print("Noncanonical AA–AG junctions: 1")
print("Transition intron length: 1996 bp")
print("Approximate transition position (aa):", round(transition_aa, 2))
print("Translation reconstruction: PASS")

# ------------------------------------------------
# 5. Build plotting data
# ------------------------------------------------

display_rows = []

for order, (species, gene_id) in enumerate(gene_order, start=1):
    length = expected_lengths[(species, gene_id)]

    display_rows.append({
        "plot_order": order,
        "species": species,
        "species_label": species_display[species],
        "gene_id": gene_id,
        "protein_length_aa": length,
        "selected_immune_candidate": bool(
            s11.loc[
                s11["species"].eq(species) &
                s11["gene_id"].eq(gene_id),
                "selected_immune_candidate"
            ].iloc[0]
        ),
    })

protein_plot = pd.DataFrame(display_rows)

domain_plot = hits[
    [
        "species", "gene_id", "sequence_length",
        "signature_accession", "signature_description",
        "start", "end", "score"
    ]
].copy()

domain_plot = domain_plot.merge(
    protein_plot[["species", "gene_id", "plot_order"]],
    on=["species", "gene_id"],
    how="left",
    validate="many_to_one",
)

assert domain_plot["plot_order"].notna().all()
domain_plot = domain_plot.sort_values(
    ["plot_order", "start", "end"]
).reset_index(drop=True)

print("\n3. PROTEIN PLOTTING DATA")
print("-" * 78)
print(protein_plot.to_string(index=False))

print("\n4. DOMAIN PLOTTING DATA")
print("-" * 78)
print(
    domain_plot[
        ["species", "gene_id", "signature_accession", "start", "end"]
    ].to_string(index=False)
)

# ------------------------------------------------
# 6. Figure design
# ------------------------------------------------

colors = {
    "PF00270": "#3978A8",
    "PF00271": "#71B3C7",
    "PF00079": "#D98C45",
}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "savefig.dpi": 300,
})

fig = plt.figure(figsize=(15.6, 10.3))

gs = fig.add_gridspec(
    2, 1,
    height_ratios=[2.25, 1],
    left=0.29,
    right=0.91,
    top=0.91,
    bottom=0.16,
    hspace=0.47,
)

ax_a = fig.add_subplot(gs[0])
ax_b = fig.add_subplot(gs[1])

max_length = 2250
bar_height = 0.34
y_positions = np.arange(7)[::-1]

# ------------------------------------------------
# 7. Panel A: Seven original proteins
# ------------------------------------------------

for i, row in protein_plot.iterrows():

    y = y_positions[i]
    species = row["species"]
    gene_id = row["gene_id"]
    length = int(row["protein_length_aa"])

    ax_a.plot(
        [1, length], [y, y],
        color="#84919C",
        linewidth=7.5,
        solid_capstyle="butt",
        zorder=1,
    )

    protein_domains = domain_plot.loc[
        domain_plot["species"].eq(species) &
        domain_plot["gene_id"].eq(gene_id)
    ]

    for domain in protein_domains.itertuples(index=False):

        start = int(domain.start)
        end = int(domain.end)

        ax_a.add_patch(
            Rectangle(
                (start, y - bar_height / 2),
                end - start + 1,
                bar_height,
                facecolor=colors[domain.signature_accession],
                edgecolor="#263645",
                linewidth=0.6,
                zorder=3,
            )
        )

    label = (
        f"{row['species_label']}  |  {gene_id}"
    )

    if species == "Megachile_rotundata":
        label += "  [review flagged]"

    ax_a.text(
        -45, y,
        label,
        ha="right",
        va="center",
        fontsize=9.1,
        fontstyle="italic" if species != "Megachile_rotundata" else "normal",
        clip_on=False,
    )

    ax_a.text(
        length + 24, y,
        f"{length:,} aa",
        ha="left",
        va="center",
        fontsize=9,
        color="#263645",
    )

# Separators between species groups.
for separator_y in (5.5, 3.5, 1.5):
    ax_a.axhline(
        separator_y,
        color="#E2E6E9",
        linewidth=0.8,
        zorder=0,
    )

ax_a.set_xlim(0, max_length)
ax_a.set_ylim(-0.7, 6.7)
ax_a.set_yticks([])
ax_a.set_xlabel("Position in original annotated protein (amino acids)")
ax_a.set_title(
    "A  Original OG0000186 protein architectures",
    loc="left",
    fontsize=12,
    fontweight="bold",
    pad=15,
)

ax_a.spines["left"].set_visible(False)
ax_a.spines["right"].set_visible(False)
ax_a.spines["top"].set_visible(False)
ax_a.grid(axis="x", color="#EBEEF0", linewidth=0.7)
ax_a.set_axisbelow(True)

legend_handles = [
    Patch(
        facecolor=colors["PF00270"],
        edgecolor="#263645",
        label="PF00270 · DEAD/DEAH helicase",
    ),
    Patch(
        facecolor=colors["PF00271"],
        edgecolor="#263645",
        label="PF00271 · Helicase C-terminal",
    ),
    Patch(
        facecolor=colors["PF00079"],
        edgecolor="#263645",
        label="PF00079 · Serpin",
    ),
]

ax_a.legend(
    handles=legend_handles,
    loc="upper left",
    bbox_to_anchor=(0, -0.16),
    ncol=3,
    frameon=False,
    fontsize=8.5,
)

# ------------------------------------------------
# 8. Panel B: Enlarged original M. rotundata model
# ------------------------------------------------

ax_b.plot(
    [1, 2134], [0, 0],
    color="#84919C",
    linewidth=12,
    solid_capstyle="butt",
    zorder=1,
)

for domain in m_hits.itertuples(index=False):

    start = int(domain.start)
    end = int(domain.end)

    ax_b.add_patch(
        Rectangle(
            (start, -0.17),
            end - start + 1,
            0.34,
            facecolor=colors[domain.signature_accession],
            edgecolor="#263645",
            linewidth=0.7,
            zorder=3,
        )
    )

# The marker refers to the junction in the ORIGINAL model.
ax_b.axvline(
    transition_aa,
    ymin=0.27,
    ymax=0.80,
    color="#A03D46",
    linestyle="--",
    linewidth=1.6,
    zorder=4,
)

ax_b.annotate(
    "AA–AG splice junction\n(1,996-bp intron)",
    xy=(transition_aa, 0.28),
    xytext=(transition_aa + 165, 0.73),
    arrowprops={
        "arrowstyle": "-",
        "color": "#A03D46",
        "linewidth": 1,
    },
    color="#A03D46",
    fontsize=9,
    ha="left",
    va="bottom",
)

for signature, start, end in m_domains:

    center = (start + end) / 2

    ax_b.text(
        center, -0.34,
        signature,
        ha="center",
        va="top",
        fontsize=8.2,
        color="#263645",
    )

ax_b.text(
    1, -0.78,
    "Original annotation: gene-Fancm / XP_076391800.1 (2,134 aa)",
    fontsize=9.5,
    ha="left",
    color="#263645",
)

ax_b.set_xlim(0, max_length)
ax_b.set_ylim(-1.0, 1.25)
ax_b.set_yticks([])
ax_b.set_xlabel("Amino-acid position in original annotated protein")
ax_b.set_title(
    "B  Enlarged M. rotundata composite annotation",
    loc="left",
    fontsize=12,
    fontweight="bold",
    pad=14,
)

ax_b.spines["left"].set_visible(False)
ax_b.spines["right"].set_visible(False)
ax_b.spines["top"].set_visible(False)
ax_b.grid(axis="x", color="#EBEEF0", linewidth=0.7)
ax_b.set_axisbelow(True)

fig.text(
    0.29,
    0.075,
    "Pfam domains are positioned using original protein coordinates. "
    "The noncanonical junction flags a model for review; "
    "it does not confirm a fusion or a corrected gene structure.",
    ha="left",
    fontsize=9,
    color="#48535D",
)

# ------------------------------------------------
# 9. Export
# ------------------------------------------------

stem = "Figure_6_OG0000186_FANCM_Serpin_Domain_Architecture"

pdf_path = figure_dir / f"{stem}.pdf"
png_path = figure_dir / f"{stem}.png"

protein_csv = manifest_dir / "Figure_6_protein_plotting_data.csv"
domain_csv = manifest_dir / "Figure_6_domain_plotting_data.csv"
provenance_csv = manifest_dir / "Figure_6_source_provenance.csv"
validation_csv = manifest_dir / "Figure_6_validation.csv"
caption_path = caption_dir / "Figure_6_caption.txt"

fig.savefig(pdf_path, format="pdf", facecolor="white")
fig.savefig(png_path, format="png", dpi=300, facecolor="white")

plt.show()
plt.close(fig)

protein_plot.to_csv(protein_csv, index=False)
domain_plot.to_csv(domain_csv, index=False)

# ------------------------------------------------
# 10. Caption
# ------------------------------------------------

caption = (
    "Figure 6. Comparative Pfam protein-domain architecture of "
    "orthogroup OG0000186 across four bee species.\n\n"
    "(A) Original annotated protein models for seven OG0000186 "
    "members from Megachile rotundata, Apis mellifera, "
    "Bombus terrestris, and Bombus impatiens. Protein backbones "
    "and detected Pfam domains are shown to a common amino-acid "
    "scale. PF00270 denotes the DEAD/DEAH-box helicase domain; "
    "PF00271 denotes the helicase C-terminal domain; and PF00079 "
    "denotes the serpin domain. The M. rotundata gene-Fancm "
    "annotation encodes a 2,134-aa protein containing two "
    "helicase-associated domains and two serpin domains. "
    "The other three species have separately annotated "
    "FANCM-like and serpin-domain proteins within this orthogroup. "
    "(B) Enlarged view of the original M. rotundata protein "
    "XP_076391800.1. Its PF00270, PF00271, and two PF00079 "
    "domains occupy amino-acid positions 36–197, 378–498, "
    "1,365–1,730, and 1,771–2,133, respectively. The dashed "
    "marker indicates the approximate position of a noncanonical "
    "AA–AG splice junction spanning a 1,996-bp intron in the "
    "original annotated gene model. The annotation has been "
    "flagged for further review; the evidence does not establish "
    "a confirmed gene fusion, corrected gene model, or "
    "experimentally validated immune function. Provisional "
    "alternative coding models are not plotted."
)

caption_path.write_text(caption + "\n", encoding="utf-8")

# ------------------------------------------------
# 11. Provenance
# ------------------------------------------------

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(
            lambda: handle.read(1024 * 1024), b""
        ):
            digest.update(chunk)
    return digest.hexdigest()

provenance = pd.DataFrame([
    {
        "figure": "Figure 6",
        "source_file": str(path.relative_to(root)),
        "sha256": sha256(path),
        "source_role": label,
    }
    for label, path in sources.items()
])

provenance.to_csv(provenance_csv, index=False)

# ------------------------------------------------
# 12. Export validation
# ------------------------------------------------

saved_proteins = pd.read_csv(protein_csv)
saved_domains = pd.read_csv(domain_csv)

pd.testing.assert_frame_equal(
    saved_proteins,
    protein_plot,
    check_dtype=False,
    check_names=False,
)

pd.testing.assert_frame_equal(
    saved_domains,
    domain_plot,
    check_dtype=False,
    check_names=False,
)

with pdf_path.open("rb") as handle:
    assert handle.read(5) == b"%PDF-"

with png_path.open("rb") as handle:
    assert handle.read(8) == b"\x89PNG\r\n\x1a\n"

assert pdf_path.stat().st_size > 10000
assert png_path.stat().st_size > 10000

for row in provenance.itertuples(index=False):
    assert sha256(root / row.source_file) == row.sha256

assert "AA–AG" in caption_path.read_text(encoding="utf-8")
assert "not plotted" in caption_path.read_text(encoding="utf-8")

checks = [
    ("Original protein inventory", len(protein_plot) == 7, "7 proteins"),
    ("Pfam domain inventory", len(domain_plot) == 15, "15 hits"),
    ("Main Table 5 agreement", True, "7 proteins reconciled"),
    ("Supplementary Table S11 agreement", True, "7 proteins reconciled"),
    ("Original protein lengths", True, "All 7 lengths verified"),
    ("Composite architecture", m_domains == expected_m_domains,
     "Four original M. rotundata domain intervals"),
    ("Original translation", int(t["internal_stop_count"]) == 0,
     "Exact 2,134-aa reference translation"),
    ("Noncanonical junction", int(splice_counts.get("AA-AG", 0)) == 1,
     "One AA–AG junction"),
    ("Plotting data round-trip", True, "Protein and domain CSVs"),
    ("PDF and PNG integrity", True, "Both exports verified"),
    ("Source provenance", len(provenance) == 8,
     "Eight SHA-256 source records"),
]

validation = pd.DataFrame([
    {
        "check": name,
        "status": "PASS" if passed else "FAIL",
        "detail": detail,
    }
    for name, passed, detail in checks
])

assert validation["status"].eq("PASS").all()
validation.to_csv(validation_csv, index=False)

# ------------------------------------------------
# 13. Final report
# ------------------------------------------------

print("\n5. OUTPUT FILES")
print("-" * 78)

for path in (
    pdf_path,
    png_path,
    protein_csv,
    domain_csv,
    provenance_csv,
    validation_csv,
    caption_path,
):
    print(path.relative_to(root))

print("\n6. VALIDATION")
print("-" * 78)
print(validation.to_string(index=False))

print("\n7. SCIENTIFIC SCOPE")
print("-" * 78)
print("Original annotations displayed: 7")
print("Original Pfam domains displayed: 15")
print("Provisional split proteins displayed: 0")
print("Confirmed gene fusion claimed: NO")
print("Experimentally validated immune function claimed: NO")
print("Original source files modified: NO")

print(
    "\nManuscript Assembly Cell 39 "
    "completed successfully."
)
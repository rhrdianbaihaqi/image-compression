"""
Generate visualization charts for README documentation.
"""
import os
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(PROJECT_DIR / ".mplconfig"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from PIL import Image


HASIL = PROJECT_DIR / "hasil"
HASIL.mkdir(exist_ok=True)


# ── 1. Huffman: Before vs After Compression ──────────────────────────
def vis_huffman():
    labels = ["Sebelum\nKompresi", "Setelah\nKompresi"]
    values = [168, 45]
    colors = ["#4A90D9", "#2ECC71"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels, values, color=colors, width=0.5, edgecolor="white", linewidth=1.5)

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 4,
                f"{val} bit", ha="center", va="bottom", fontsize=14, fontweight="bold")

    ax.set_ylabel("Ukuran (bit)", fontsize=12)
    ax.set_title('Huffman Encoding — Perbandingan Ukuran\nData: "AAAAAAABCCCCCCDDEEEEE"',
                 fontsize=13, fontweight="bold", pad=12)
    ax.set_ylim(0, 200)
    ax.spines[["top", "right"]].set_visible(False)

    # annotation arrow
    ax.annotate("Hemat 73.21 %", xy=(1, 45), xytext=(1.35, 120),
                fontsize=12, fontweight="bold", color="#E74C3C",
                arrowprops=dict(arrowstyle="->", color="#E74C3C", lw=2))

    fig.tight_layout()
    fig.savefig(HASIL / "vis_huffman_comparison.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("✅ vis_huffman_comparison.png")


# ── 2. Huffman: Code Table ───────────────────────────────────────────
def vis_huffman_table():
    codes = {"A": "11", "B": "000", "C": "10", "D": "001", "E": "01"}
    freqs = {"A": 7, "B": 1, "C": 6, "D": 2, "E": 5}

    symbols = sorted(codes.keys())
    code_lens = [len(codes[s]) for s in symbols]
    freq_vals = [freqs[s] for s in symbols]

    fig, ax = plt.subplots(figsize=(8, 4.5))

    x = np.arange(len(symbols))
    w = 0.35

    bars1 = ax.bar(x - w/2, freq_vals, w, label="Frekuensi", color="#3498DB", edgecolor="white")
    bars2 = ax.bar(x + w/2, code_lens, w, label="Panjang Kode (bit)", color="#E67E22", edgecolor="white")

    for bar, val in zip(bars1, freq_vals):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.15,
                str(val), ha="center", fontsize=11, fontweight="bold")
    for bar, val, s in zip(bars2, code_lens, symbols):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.15,
                f'{val} → "{codes[s]}"', ha="center", fontsize=9, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(symbols, fontsize=13, fontweight="bold")
    ax.set_ylabel("Nilai", fontsize=12)
    ax.set_title("Huffman — Frekuensi vs Panjang Kode per Simbol", fontsize=13, fontweight="bold")
    ax.legend(fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, 9)

    fig.tight_layout()
    fig.savefig(HASIL / "vis_huffman_codes.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("✅ vis_huffman_codes.png")


# ── 3. K-means: Side-by-Side Original vs Compressed ─────────────────
def vis_kmeans_sidebyside():
    orig_path = PROJECT_DIR / "gambar.jpg"
    comp_path = HASIL / "compressed_kmeans_16_colors.png"

    if not orig_path.exists() or not comp_path.exists():
        print("⚠️  Gambar tidak ditemukan, skip vis_kmeans_sidebyside")
        return

    orig = Image.open(orig_path)
    comp = Image.open(comp_path)

    fig, axes = plt.subplots(1, 2, figsize=(12, 7))

    axes[0].imshow(orig)
    axes[0].set_title("Gambar Asli\n564,340 bytes", fontsize=13, fontweight="bold")
    axes[0].axis("off")

    axes[1].imshow(comp)
    axes[1].set_title("Hasil K-Means (K=16)\n350,371 bytes (PNG)", fontsize=13, fontweight="bold")
    axes[1].axis("off")

    fig.suptitle("K-Means Clustering — Perbandingan Visual", fontsize=15, fontweight="bold", y=1.0)
    fig.tight_layout()
    fig.savefig(HASIL / "vis_kmeans_comparison.png", dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("✅ vis_kmeans_comparison.png")


# ── 4. K-means: File Size Comparison ────────────────────────────────
def vis_kmeans_filesize():
    labels = ["Asli\n(JPG)", "Kompresi\n(PNG)", "Kompresi\n(JPG)"]
    sizes = [564340, 350371, 418527]
    colors = ["#E74C3C", "#2ECC71", "#3498DB"]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(labels, [s / 1024 for s in sizes], color=colors, width=0.5, edgecolor="white", linewidth=1.5)

    for bar, sz in zip(bars, sizes):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8,
                f"{sz:,} B\n({sz/1024:.1f} KB)", ha="center", fontsize=10, fontweight="bold")

    ax.set_ylabel("Ukuran (KB)", fontsize=12)
    ax.set_title("K-Means — Perbandingan Ukuran File", fontsize=13, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylim(0, 650)

    fig.tight_layout()
    fig.savefig(HASIL / "vis_kmeans_filesize.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("✅ vis_kmeans_filesize.png")


# ── 5. Arithmetic Coding: Interval Narrowing ────────────────────────
def vis_arithmetic_intervals():
    steps = [
        ("Start",   0.0,                  1.0),
        ("B",       0.0,                  0.14285714285714285),
        ("A",       0.02040816326530612,  0.08163265306122448),
        ("N",       0.0553935860058309,   0.07288629737609328),
        ("A",       0.05789254477301124,  0.06538942107455226),
        ("N",       0.06217647408817754,  0.06431843874576068),
        ("A",       0.06248246903926084,  0.06340045389251076),
        ("$",       0.06326931319918934,  0.06340045389251076),
    ]

    fig, ax = plt.subplots(figsize=(10, 5))
    colors_map = plt.cm.viridis(np.linspace(0.15, 0.85, len(steps)))

    y_positions = list(range(len(steps) - 1, -1, -1))

    for i, ((label, lo, hi), y) in enumerate(zip(steps, y_positions)):
        width = hi - lo
        rect = mpatches.FancyBboxPatch((lo, y - 0.3), width, 0.6,
                                        boxstyle="round,pad=0.02",
                                        facecolor=colors_map[i], alpha=0.8, edgecolor="black", linewidth=1)
        ax.add_patch(rect)

        # label
        cx = lo + width / 2
        if i == 0:
            ax.text(-0.05, y, f"{label}", ha="right", va="center", fontsize=11, fontweight="bold")
        else:
            ax.text(-0.05, y, f"+ '{label}'", ha="right", va="center", fontsize=11, fontweight="bold")

        # range text
        if width > 0.08:
            ax.text(cx, y, f"[{lo:.4f}, {hi:.4f}]", ha="center", va="center", fontsize=8, color="white", fontweight="bold")
        else:
            ax.text(hi + 0.01, y, f"[{lo:.6f}, {hi:.6f}]", ha="left", va="center", fontsize=8)

    ax.set_xlim(-0.15, 1.15)
    ax.set_ylim(-0.8, len(steps) - 0.2)
    ax.set_xlabel("Interval [0, 1]", fontsize=12)
    ax.set_title('Arithmetic Coding — Penyempitan Interval\nData: "BANANA$"', fontsize=13, fontweight="bold")
    ax.set_yticks([])
    ax.spines[["top", "right", "left"]].set_visible(False)

    # final tag marker
    tag = 0.06333488354585004
    ax.axvline(tag, color="#E74C3C", linewidth=1.5, linestyle="--", alpha=0.7)
    ax.text(tag + 0.02, -0.5, f"Tag = {tag:.10f}", fontsize=9, color="#E74C3C", fontweight="bold")

    fig.tight_layout()
    fig.savefig(HASIL / "vis_arithmetic_intervals.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("✅ vis_arithmetic_intervals.png")


# ── 6. Overall Summary ──────────────────────────────────────────────
def vis_summary():
    fig, ax = plt.subplots(figsize=(8, 4.5))

    algos = ["Huffman\nEncoding", "K-Means\n(PNG)", "K-Means\n(JPG)"]
    savings = [73.21, 37.91, 25.84]
    colors = ["#9B59B6", "#2ECC71", "#3498DB"]

    bars = ax.barh(algos, savings, color=colors, height=0.5, edgecolor="white", linewidth=1.5)

    for bar, val in zip(bars, savings):
        ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
                f"{val}%", va="center", fontsize=13, fontweight="bold")

    ax.set_xlabel("Penghematan Ukuran (%)", fontsize=12)
    ax.set_title("Ringkasan Penghematan — Semua Algoritma", fontsize=13, fontweight="bold")
    ax.set_xlim(0, 90)
    ax.spines[["top", "right"]].set_visible(False)
    ax.invert_yaxis()

    fig.tight_layout()
    fig.savefig(HASIL / "vis_summary.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("✅ vis_summary.png")


if __name__ == "__main__":
    vis_huffman()
    vis_huffman_table()
    vis_kmeans_sidebyside()
    vis_kmeans_filesize()
    vis_arithmetic_intervals()
    vis_summary()
    print("\n🎉 Semua visualisasi berhasil di-generate!")

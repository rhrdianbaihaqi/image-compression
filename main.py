# ============================================================
# CHALLENGE IMAGE COMPRESSION
# Implementasi:
# 1. Huffman Encoding
# 2. K-means Clustering Image Compression
# 3. Arithmetic Coding
# ============================================================

import argparse
import heapq
import os
from pathlib import Path
import sys

import numpy as np

# Pakai direktori config lokal yang writable agar matplotlib tidak warning.
PROJECT_DIR = Path(__file__).resolve().parent
DEFAULT_MPLCONFIGDIR = PROJECT_DIR / ".mplconfig"
os.environ.setdefault("MPLCONFIGDIR", str(DEFAULT_MPLCONFIGDIR))
DEFAULT_MPLCONFIGDIR.mkdir(exist_ok=True)

import matplotlib.pyplot as plt

from collections import Counter
from PIL import Image
from sklearn.cluster import KMeans


# ============================================================
# 1. HUFFMAN ENCODING
# ============================================================

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    frequency = Counter(text)
    heap = []

    for char, freq in frequency.items():
        heapq.heappush(heap, HuffmanNode(char, freq))

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    return heap[0]


def generate_huffman_codes(node, current_code="", codes=None):
    if codes is None:
        codes = {}

    if node is None:
        return codes

    if node.char is not None:
        # Edge case: jika hanya ada 1 karakter unik, root = leaf,
        # assign kode "0" agar encode/decode tetap bekerja.
        codes[node.char] = current_code if current_code else "0"
        return codes

    generate_huffman_codes(node.left, current_code + "0", codes)
    generate_huffman_codes(node.right, current_code + "1", codes)

    return codes


def huffman_encode(text):
    tree = build_huffman_tree(text)
    codes = generate_huffman_codes(tree)

    encoded_text = ""
    for char in text:
        encoded_text += codes[char]

    return encoded_text, tree, codes


def huffman_decode(encoded_text, tree):
    # Edge case: jika tree root adalah leaf (hanya 1 karakter unik),
    # setiap bit mewakili satu kemunculan karakter tersebut.
    if tree.left is None and tree.right is None:
        return tree.char * len(encoded_text)

    decoded_text = ""
    current_node = tree

    for bit in encoded_text:
        if bit == "0":
            current_node = current_node.left
        else:
            current_node = current_node.right

        if current_node.char is not None:
            decoded_text += current_node.char
            current_node = tree

    return decoded_text


def calculate_huffman_compression(text, encoded_text):
    original_size = len(text) * 8
    compressed_size = len(encoded_text)
    compression_ratio = compressed_size / original_size
    saving_percentage = (1 - compression_ratio) * 100

    return original_size, compressed_size, compression_ratio, saving_percentage


def run_huffman_example():
    print("\n" + "=" * 60)
    print("1. HUFFMAN ENCODING")
    print("=" * 60)

    text = "AAAAAAABCCCCCCDDEEEEE"

    encoded_text, tree, codes = huffman_encode(text)
    decoded_text = huffman_decode(encoded_text, tree)

    original_size, compressed_size, ratio, saving = calculate_huffman_compression(
        text, encoded_text
    )

    print("Data asli               :", text)
    print("Frekuensi karakter      :", dict(Counter(text)))
    print("Kode Huffman            :", codes)
    print("Hasil encoded           :", encoded_text)
    print("Hasil decoded           :", decoded_text)
    print("Decode sama dengan asli :", text == decoded_text)
    print("Ukuran sebelum kompresi :", original_size, "bit")
    print("Ukuran setelah kompresi :", compressed_size, "bit")
    print("Compression ratio       :", round(ratio, 3))
    print("Penghematan ukuran      :", round(saving, 2), "%")


# ============================================================
# 2. IMAGE COMPRESSION USING K-MEANS CLUSTERING
# ============================================================

def compress_image_kmeans(image_path, k=16, output_folder="hasil", show_plot=True):
    print("\n" + "=" * 60)
    print("2. IMAGE COMPRESSION MENGGUNAKAN K-MEANS CLUSTERING")
    print("=" * 60)

    image_path = Path(image_path)
    output_folder = Path(output_folder)

    if not image_path.exists():
        print(f"File gambar tidak ditemukan: {image_path}")
        print("Pastikan file gambar bernama 'gambar.jpg' berada di folder yang sama.")
        return

    output_folder.mkdir(parents=True, exist_ok=True)

    image = Image.open(image_path).convert("RGB")
    image_np = np.array(image)

    height, width, channels = image_np.shape

    # Mengubah gambar dari bentuk 3D menjadi 2D
    # Dari: tinggi x lebar x RGB
    # Menjadi: jumlah piksel x RGB
    pixels = image_np.reshape(-1, 3)

    # Proses K-means
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(pixels)

    # Setiap piksel diganti dengan warna centroid cluster terdekat
    compressed_pixels = kmeans.cluster_centers_[kmeans.labels_]
    compressed_pixels = np.clip(compressed_pixels, 0, 255).astype("uint8")

    compressed_image_np = compressed_pixels.reshape(height, width, channels)
    compressed_image = Image.fromarray(compressed_image_np)

    output_png = output_folder / f"compressed_kmeans_{k}_colors.png"
    output_jpg = output_folder / f"compressed_kmeans_{k}_colors.jpg"

    compressed_image.save(output_png)
    compressed_image.save(output_jpg, quality=85)

    original_size = image_path.stat().st_size
    compressed_png_size = output_png.stat().st_size
    compressed_jpg_size = output_jpg.stat().st_size

    saving_png = (1 - compressed_png_size / original_size) * 100
    saving_jpg = (1 - compressed_jpg_size / original_size) * 100

    print("Nama file gambar asli       :", image_path)
    print("Resolusi gambar             :", width, "x", height)
    print("Jumlah cluster warna K      :", k)
    print("Ukuran gambar asli          :", original_size, "bytes")
    print("Ukuran hasil PNG            :", compressed_png_size, "bytes")
    print("Ukuran hasil JPG            :", compressed_jpg_size, "bytes")
    print("Penghematan PNG             :", round(saving_png, 2), "%")
    print("Penghematan JPG             :", round(saving_jpg, 2), "%")
    print("File PNG disimpan sebagai   :", output_png)
    print("File JPG disimpan sebagai   :", output_jpg)

    # Menampilkan gambar asli dan hasil kompresi
    if show_plot:
        plt.figure(figsize=(10, 5))

        plt.subplot(1, 2, 1)
        plt.imshow(image)
        plt.title("Gambar Asli")
        plt.axis("off")

        plt.subplot(1, 2, 2)
        plt.imshow(compressed_image)
        plt.title(f"Hasil K-means, K={k}")
        plt.axis("off")

        plt.tight_layout()
        plt.show()


# ============================================================
# 3. ARITHMETIC CODING
# ============================================================

def calculate_probability(text):
    frequency = Counter(text)
    total = len(text)

    probability = {}
    for char, freq in frequency.items():
        probability[char] = freq / total

    return probability


def create_intervals(probability):
    intervals = {}
    low = 0.0

    for char, prob in probability.items():
        high = low + prob
        intervals[char] = (low, high)
        low = high

    return intervals


def arithmetic_encode(text):
    probability = calculate_probability(text)
    intervals = create_intervals(probability)

    low = 0.0
    high = 1.0

    print("Probabilitas karakter:")
    for char, prob in probability.items():
        print(f"{char} : {prob}")

    print("\nInterval karakter:")
    for char, interval in intervals.items():
        print(f"{char} : {interval}")

    print("\nProses Encoding:")

    for char in text:
        range_width = high - low
        char_low, char_high = intervals[char]

        new_low = low + range_width * char_low
        new_high = low + range_width * char_high

        low = new_low
        high = new_high

        print(f"Karakter {char} -> Low: {low}, High: {high}")

    tag = (low + high) / 2

    return tag, probability, len(text), low, high


def arithmetic_decode(tag, probability, message_length):
    intervals = create_intervals(probability)

    decoded_text = ""
    low = 0.0
    high = 1.0

    for _ in range(message_length):
        range_width = high - low
        value = (tag - low) / range_width

        for char, interval in intervals.items():
            char_low, char_high = interval

            if char_low <= value < char_high:
                decoded_text += char

                new_low = low + range_width * char_low
                new_high = low + range_width * char_high

                low = new_low
                high = new_high

                break

    return decoded_text


def run_arithmetic_example():
    print("\n" + "=" * 60)
    print("3. ARITHMETIC CODING")
    print("=" * 60)

    text = "BANANA$"

    tag, probability, message_length, low, high = arithmetic_encode(text)
    decoded_text = arithmetic_decode(tag, probability, message_length)

    print("\nData asli               :", text)
    print("Interval akhir low      :", low)
    print("Interval akhir high     :", high)
    print("Tag hasil encoding      :", tag)
    print("Hasil decoding          :", decoded_text)
    print("Decode sama dengan asli :", text == decoded_text)


# ============================================================
# MAIN PROGRAM
# ============================================================

def parse_args():
    parser = argparse.ArgumentParser(
        description="Demo kompresi dengan Huffman, K-Means, dan Arithmetic Coding."
    )
    parser.add_argument(
        "--image",
        default="gambar.jpg",
        help="Path ke file gambar input. Default: gambar.jpg",
    )
    parser.add_argument(
        "--k",
        type=int,
        default=16,
        help="Jumlah cluster warna untuk kompresi K-Means. Default: 16",
    )
    parser.add_argument(
        "--output-folder",
        default="hasil",
        help="Folder output hasil kompresi. Default: hasil",
    )
    parser.add_argument(
        "--no-plot",
        action="store_true",
        help="Jangan tampilkan preview matplotlib.",
    )
    parser.add_argument(
        "--report-file",
        help="Simpan seluruh output console ke file ini.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    report_handle = None

    if args.report_file:
        report_path = Path(args.report_file)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_handle = report_path.open("w", encoding="utf-8")
        sys.stdout = report_handle

    run_huffman_example()
    compress_image_kmeans(
        args.image,
        k=args.k,
        output_folder=args.output_folder,
        show_plot=not args.no_plot,
    )
    run_arithmetic_example()

    if report_handle is not None:
        report_handle.close()


if __name__ == "__main__":
    main()

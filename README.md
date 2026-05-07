# 🗜️ Image Compression Challenge

Implementasi tiga algoritma kompresi data/citra menggunakan Python:
**Huffman Encoding**, **K-Means Clustering**, dan **Arithmetic Coding**.

> Proyek ini dibuat sebagai challenge implementasi algoritma kompresi citra (image compression) yang mencakup teknik **lossless** (Huffman, Arithmetic) dan **lossy** (K-Means Clustering).

---

## 📖 Daftar Isi

- [Apa itu Kompresi Data?](#-apa-itu-kompresi-data)
- [Jenis Kompresi Data](#-jenis-kompresi-data)
- [Klasifikasi Teknik Kompresi](#-klasifikasi-teknik-kompresi)
- [Algoritma yang Diimplementasikan](#-algoritma-yang-diimplementasikan)
  - [1. Huffman Encoding](#1-huffman-encoding)
  - [2. K-Means Clustering](#2-k-means-clustering-image-compression)
  - [3. Arithmetic Coding](#3-arithmetic-coding)
- [Hasil & Visualisasi](#-hasil--visualisasi)
- [Cara Menjalankan](#-cara-menjalankan)
- [Struktur Proyek](#-struktur-proyek)
- [Dependencies](#-dependencies)

---

## 📚 Apa itu Kompresi Data?

**Kompresi data** adalah proses pengkodean informasi menggunakan bit atau *information-bearing unit* yang lebih ringan dari representasi data yang tidak terkodekan. Tujuannya:

| Keunggulan | Penjelasan |
|-----------|------------|
| 💾 Mengecilkan penyimpanan | File yang lebih kecil menghemat ruang disk |
| 🚀 Mempercepat pengiriman | Transfer data menjadi lebih cepat |
| 📡 Memperkecil bandwidth | Mengurangi kebutuhan bandwidth jaringan |

Kompresi dapat diterapkan pada berbagai jenis data:

| Jenis Data | Format |
|-----------|--------|
| Teks/Biner | TXT, BIN |
| Gambar | JPEG, PNG, TIFF |
| Audio | MP3, AAC, WMA |
| Video | MPEG, H.261, H.263 |

---

## 🔀 Jenis Kompresi Data

### Berdasarkan Mode Penerima

| Mode | Deskripsi | Contoh |
|------|-----------|--------|
| **Dialogue Mode** | Real-time, delay < 150ms (50ms kompresi/dekompresi + 100ms transmisi) | Video conference |
| **Retrieval Mode** | Tidak real-time, mendukung fast-forward, rewind, random access | Streaming on-demand |

### Berdasarkan Output

| Jenis | Deskripsi | Contoh |
|-------|-----------|--------|
| **Lossy** | Data hasil dekompresi tidak identik dengan asli, tapi "cukup" untuk digunakan. Membuang bagian data yang tidak begitu dirasakan manusia. | JPEG, MP3, MPEG |
| **Lossless** | Data hasil dekompresi **tepat sama** dengan data asli. | ZIP, RAR, PNG, GIF |

---

## 🏗️ Klasifikasi Teknik Kompresi

```
Teknik Kompresi
├── 1. Entropy Encoding (Lossless)
│   ├── Run-length Coding
│   ├── Huffman Coding        ← diimplementasikan ✅
│   └── Arithmetic Coding     ← diimplementasikan ✅
│
├── 2. Source Coding (Lossy)
│   ├── Prediction (DPCM, DM)
│   ├── Transformation (FFT, DCT)
│   ├── Layered Coding
│   └── Vector Quantization / K-Means  ← diimplementasikan ✅
│
└── 3. Hybrid Coding (Lossy + Lossless)
    ├── JPEG
    ├── MPEG
    └── H.261
```

---

## 🧮 Algoritma yang Diimplementasikan

### 1. Huffman Encoding

> **Tipe: Lossless** — Entropy Encoding

Huffman Encoding adalah algoritma kompresi lossless yang dikembangkan oleh **David A. Huffman** (1952). Algoritma ini memberikan kode biner **lebih pendek** untuk simbol yang **lebih sering muncul**, dan kode yang lebih panjang untuk simbol yang jarang muncul.

#### Langkah Algoritma

```
1. Hitung frekuensi/probabilitas setiap simbol
2. Buat priority queue (min-heap) dari semua simbol
3. Bangun Binary Tree:
   - Ambil 2 node dengan frekuensi terkecil
   - Gabungkan menjadi node baru (frekuensi = jumlah keduanya)
   - Ulangi hingga tersisa 1 node (root)
4. Assign kode: kiri = 0, kanan = 1
5. Encode data menggunakan kode yang dihasilkan
```

#### Implementasi

```python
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
```

#### Hasil Percobaan

Data input: `"AAAAAAABCCCCCCDDEEEEE"` (21 karakter)

| Simbol | Frekuensi | Kode Huffman | Panjang |
|--------|-----------|-------------|---------|
| A | 7 | `11` | 2 bit |
| C | 6 | `10` | 2 bit |
| E | 5 | `01` | 2 bit |
| D | 2 | `001` | 3 bit |
| B | 1 | `000` | 3 bit |

```
Data asli               : AAAAAAABCCCCCCDDEEEEE
Hasil encoded           : 111111111111110001010101010100010010101010101
Hasil decoded           : AAAAAAABCCCCCCDDEEEEE
Decode sama dengan asli : True
```

| Metrik | Nilai |
|--------|-------|
| Ukuran sebelum kompresi | **168 bit** (21 × 8 bit ASCII) |
| Ukuran setelah kompresi | **45 bit** |
| Compression ratio | **0.268** |
| Penghematan ukuran | **73.21%** |

![Huffman — Perbandingan Ukuran](hasil/vis_huffman_comparison.png)

![Huffman — Frekuensi vs Panjang Kode](hasil/vis_huffman_codes.png)

> 💡 **Insight**: Simbol dengan frekuensi tertinggi (A=7) mendapat kode terpendek (2 bit), sedangkan simbol dengan frekuensi terendah (B=1) mendapat kode terpanjang (3 bit). Ini adalah inti dari efisiensi Huffman.

---

### 2. K-Means Clustering Image Compression

> **Tipe: Lossy** — Source Coding (Vector Quantization)

K-Means Clustering mengelompokkan semua warna piksel dalam gambar menjadi **K cluster**, kemudian mengganti setiap piksel dengan warna centroid cluster terdekatnya. Hasilnya, gambar hanya memiliki K warna unik, sehingga ukuran file lebih kecil.

#### Langkah Algoritma

```
1. Baca gambar dan konversi ke RGB
2. Flatten dari 3D (H×W×3) ke 2D (H*W × 3)
3. Terapkan K-Means clustering (K = jumlah warna target)
4. Ganti setiap piksel dengan centroid cluster-nya
5. Reshape kembali ke dimensi asli
6. Simpan gambar terkompresi
```

#### Implementasi

```python
def compress_image_kmeans(image_path, k=16):
    image = Image.open(image_path).convert("RGB")
    image_np = np.array(image)
    height, width, channels = image_np.shape

    # Flatten: (H*W, 3)
    pixels = image_np.reshape(-1, 3)

    # K-Means clustering
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(pixels)

    # Ganti setiap piksel dengan centroid cluster
    compressed_pixels = kmeans.cluster_centers_[kmeans.labels_]
    compressed_pixels = np.clip(compressed_pixels, 0, 255).astype("uint8")

    compressed_image_np = compressed_pixels.reshape(height, width, channels)
    compressed_image = Image.fromarray(compressed_image_np)
    compressed_image.save("compressed.png")
```

#### Hasil Percobaan

Data input: `gambar.jpg` (1536 × 1961 piksel)

| Metrik | Nilai |
|--------|-------|
| Resolusi gambar | 1536 × 1961 |
| Jumlah cluster (K) | 16 |
| Ukuran gambar asli | **564,340 bytes** |
| Ukuran hasil PNG | **350,371 bytes** |
| Ukuran hasil JPG | **418,527 bytes** |
| Penghematan PNG | **37.91%** |
| Penghematan JPG | **25.84%** |

![K-Means — Perbandingan Visual](hasil/vis_kmeans_comparison.png)

![K-Means — Perbandingan Ukuran File](hasil/vis_kmeans_filesize.png)

> 💡 **Insight**: Dengan hanya 16 warna (dari ribuan warna asli), gambar masih terlihat hampir identik secara visual. Ini karena K-Means memilih 16 warna yang paling "representatif" dari seluruh gambar. Format PNG menghasilkan penghematan lebih besar (37.91%) karena algoritma PNG internal lebih efisien dalam mengompresi gambar dengan palet warna terbatas.

---

### 3. Arithmetic Coding

> **Tipe: Lossless** — Entropy Encoding

Arithmetic Coding mengkodekan **seluruh pesan** menjadi **satu bilangan desimal** antara 0.0 dan 1.0. Setiap simbol mempersempit interval berdasarkan probabilitasnya. Semakin sering simbol muncul, semakin lebar sub-interval yang dimilikinya, sehingga semakin sedikit bit yang dibutuhkan.

#### Langkah Algoritma

```
1. Hitung probabilitas setiap simbol
2. Buat interval [0, 1) yang dibagi berdasarkan probabilitas
3. Untuk setiap karakter dalam pesan:
   - Persempit interval berdasarkan sub-interval karakter tersebut
4. Tag = titik tengah interval akhir → ini adalah hasil encoding
5. Decode: gunakan tag untuk merekonstruksi pesan
```

#### Implementasi

```python
def arithmetic_encode(text):
    probability = calculate_probability(text)
    intervals = create_intervals(probability)
    low, high = 0.0, 1.0

    for char in text:
        range_width = high - low
        char_low, char_high = intervals[char]
        new_low = low + range_width * char_low
        new_high = low + range_width * char_high
        low, high = new_low, new_high

    tag = (low + high) / 2
    return tag, probability, len(text), low, high
```

#### Hasil Percobaan

Data input: `"BANANA$"` (7 karakter)

**Probabilitas & Interval:**

| Simbol | Probabilitas | Interval |
|--------|-------------|----------|
| B | 0.1429 (1/7) | [0.0000, 0.1429) |
| A | 0.4286 (3/7) | [0.1429, 0.5714) |
| N | 0.2857 (2/7) | [0.5714, 0.8571) |
| $ | 0.1429 (1/7) | [0.8571, 1.0000) |

**Proses Penyempitan Interval:**

| Langkah | Karakter | Low | High |
|---------|----------|-----|------|
| 1 | B | 0.00000000 | 0.14285714 |
| 2 | A | 0.02040816 | 0.08163265 |
| 3 | N | 0.05539359 | 0.07288630 |
| 4 | A | 0.05789254 | 0.06538942 |
| 5 | N | 0.06217647 | 0.06431844 |
| 6 | A | 0.06248247 | 0.06340045 |
| 7 | $ | 0.06326931 | 0.06340045 |

```
Data asli               : BANANA$
Tag hasil encoding      : 0.06333488354585004
Hasil decoding          : BANANA$
Decode sama dengan asli : True
```

![Arithmetic Coding — Penyempitan Interval](hasil/vis_arithmetic_intervals.png)

> 💡 **Insight**: Setiap karakter mempersempit interval. Simbol A yang paling sering (3/7) mendapat sub-interval paling lebar sehingga interval tidak menyempit secara drastis saat A dikodekan. Seluruh pesan 7 karakter direpresentasikan oleh satu angka: `0.06333488354585004`.

---

## 📊 Hasil & Visualisasi

### Ringkasan Penghematan Semua Algoritma

![Ringkasan Penghematan](hasil/vis_summary.png)

### Perbandingan Karakteristik

| Algoritma | Tipe | Input | Compression | Reversible |
|-----------|------|-------|-------------|------------|
| Huffman Encoding | Lossless | Teks/Biner | **73.21%** penghematan | ✅ 100% tepat |
| K-Means Clustering | Lossy | Gambar | **37.91%** (PNG) | ❌ Warna berkurang |
| Arithmetic Coding | Lossless | Teks/Biner | Sub-interval based | ✅ 100% tepat |

### Output Laporan

Hasil lengkap dari eksekusi program tersimpan di [`hasil/laporan.txt`](hasil/laporan.txt):

<details>
<summary>📄 Klik untuk melihat isi laporan.txt</summary>

```

============================================================
1. HUFFMAN ENCODING
============================================================
Data asli               : AAAAAAABCCCCCCDDEEEEE
Frekuensi karakter      : {'A': 7, 'B': 1, 'C': 6, 'D': 2, 'E': 5}
Kode Huffman            : {'B': '000', 'D': '001', 'E': '01', 'C': '10', 'A': '11'}
Hasil encoded           : 111111111111110001010101010100010010101010101
Hasil decoded           : AAAAAAABCCCCCCDDEEEEE
Decode sama dengan asli : True
Ukuran sebelum kompresi : 168 bit
Ukuran setelah kompresi : 45 bit
Compression ratio       : 0.268
Penghematan ukuran      : 73.21 %

============================================================
2. IMAGE COMPRESSION MENGGUNAKAN K-MEANS CLUSTERING
============================================================
Nama file gambar asli       : gambar.jpg
Resolusi gambar             : 1536 x 1961
Jumlah cluster warna K      : 16
Ukuran gambar asli          : 564340 bytes
Ukuran hasil PNG            : 350371 bytes
Ukuran hasil JPG            : 418527 bytes
Penghematan PNG             : 37.91 %
Penghematan JPG             : 25.84 %
File PNG disimpan sebagai   : hasil/compressed_kmeans_16_colors.png
File JPG disimpan sebagai   : hasil/compressed_kmeans_16_colors.jpg

============================================================
3. ARITHMETIC CODING
============================================================
Probabilitas karakter:
B : 0.14285714285714285
A : 0.42857142857142855
N : 0.2857142857142857
$ : 0.14285714285714285

Interval karakter:
B : (0.0, 0.14285714285714285)
A : (0.14285714285714285, 0.5714285714285714)
N : (0.5714285714285714, 0.8571428571428571)
$ : (0.8571428571428571, 1.0)

Proses Encoding:
Karakter B -> Low: 0.0, High: 0.14285714285714285
Karakter A -> Low: 0.02040816326530612, High: 0.08163265306122448
Karakter N -> Low: 0.0553935860058309, High: 0.07288629737609328
Karakter A -> Low: 0.05789254477301124, High: 0.06538942107455226
Karakter N -> Low: 0.06217647408817754, High: 0.06431843874576068
Karakter A -> Low: 0.06248246903926084, High: 0.06340045389251076
Karakter $ -> Low: 0.06326931319918934, High: 0.06340045389251076

Data asli               : BANANA$
Interval akhir low      : 0.06326931319918934
Interval akhir high     : 0.06340045389251076
Tag hasil encoding      : 0.06333488354585004
Hasil decoding          : BANANA$
Decode sama dengan asli : True
```

</details>

---

## 🚀 Cara Menjalankan

### Prerequisites

```bash
pip install numpy matplotlib Pillow scikit-learn
```

### Menjalankan Program

```bash
# Cara cepat (tanpa preview GUI)
./run.sh

# Dengan preview matplotlib
python3 main.py

# Custom parameter
python3 main.py --image gambar.jpg --k 32 --output-folder hasil

# Simpan output ke file laporan
python3 main.py --no-plot --report-file hasil/laporan.txt

# Generate visualisasi untuk README
python3 visuals.py
```

### CLI Options

| Flag | Default | Deskripsi |
|------|---------|-----------|
| `--image` | `gambar.jpg` | Path ke file gambar input |
| `--k` | `16` | Jumlah cluster warna K-Means |
| `--output-folder` | `hasil` | Folder output hasil kompresi |
| `--no-plot` | `false` | Jangan tampilkan preview matplotlib |
| `--report-file` | - | Simpan output console ke file |

---

## 📁 Struktur Proyek

```
image-compression-challenge/
├── main.py                  # Program utama (3 algoritma)
├── visuals.py               # Script generate visualisasi
├── test_main.py             # Unit testing (pytest)
├── run.sh                   # Shell script runner
├── gambar.jpg               # Gambar input untuk K-Means
├── README.md                # Dokumentasi (file ini)
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
│
└── hasil/                   # Folder output
    ├── laporan.txt                         # Laporan output console
    ├── compressed_kmeans_16_colors.png     # Hasil K-Means (PNG)
    ├── compressed_kmeans_16_colors.jpg     # Hasil K-Means (JPG)
    ├── vis_huffman_comparison.png          # Chart: Huffman before/after
    ├── vis_huffman_codes.png              # Chart: Huffman code table
    ├── vis_kmeans_comparison.png          # Chart: K-Means side-by-side
    ├── vis_kmeans_filesize.png            # Chart: K-Means file sizes
    ├── vis_arithmetic_intervals.png       # Chart: Arithmetic intervals
    └── vis_summary.png                    # Chart: Overall summary
```

---

## 📦 Dependencies

| Library | Versi | Kegunaan |
|---------|-------|----------|
| `numpy` | ≥1.20 | Operasi array dan matrix |
| `matplotlib` | ≥3.5 | Visualisasi dan plotting |
| `Pillow` | ≥9.0 | Baca/tulis file gambar |
| `scikit-learn` | ≥1.0 | Algoritma K-Means clustering |

---

## 📝 Referensi

- Huffman, D. A. (1952). *A Method for the Construction of Minimum-Redundancy Codes*
- Witten, I. H., Neal, R. M., & Cleary, J. G. (1987). *Arithmetic coding for data compression*. Communications of the ACM, 30(6), 520-540
- MacQueen, J. (1967). *Some Methods for Classification and Analysis of Multivariate Observations*

---

<p align="center">
  <sub>Built with ❤️ for Image Compression Challenge</sub>
</p>

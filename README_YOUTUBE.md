# Dokumentasi YouTube Scraper

Dokumentasi ini menjelaskan penggunaan dan struktur kode dari `youtube_scraper.py`.

## Deskripsi
`youtube_scraper.py` adalah skrip Python yang dirancang untuk mengumpulkan metadata video dan komentar dari YouTube berdasarkan kata kunci pencarian tertentu. Skrip ini menggunakan library `yt-dlp` yang sangat powerfull untuk ekstraksi data tanpa melakukan download video secara fisik (hanya ekstraksi data/metadata).

## Prasyarat
Sebelum menjalankan skrip ini, pastikan Anda telah menginstal library yang diperlukan:
```bash
pip install yt-dlp
```

## Cara Penggunaan
Anda dapat menjalankan skrip ini secara langsung melalui terminal atau mengintegrasikannya sebagai modul dalam proyek lain.

### Berjalan Secara Independen
Secara default, skrip dikonfigurasi untuk mencari kata kunci **"fresh graduate pencari kerja"** dan mengambil hingga 10.000 video.
```bash
python youtube_scraper.py
```

### Sebagai Modul
Anda dapat mengimpor fungsi `scrape_youtube` ke dalam skrip Python lain:
```python
from youtube_scraper import scrape_youtube

results = scrape_youtube("keyword pencarian", max_videos=10)
```

## Logika Kerja (Flow)
1. **Pencarian Video**: Skrip melakukan pencarian awal menggunakan `yt-dlp` dengan parameter `extract_flat: True` untuk mendapatkan daftar URL video dengan cepat tanpa metadata detail.
2. **Ekstraksi Metadata & Komentar**: Untuk setiap URL yang ditemukan, skrip melakukan ekstraksi mendalam (deep extraction) untuk mendapatkan:
   - **Metadata**: Judul, deskripsi, channel, jumlah view, jumlah like, tanggal upload, durasi, tag, dan jumlah komentar.
   - **Komentar**: Teks komentar, nama penulis, jumlah like pada komentar, dan timestamp.
3. **Penyimpanan**: Seluruh data yang dikumpulkan disimpan dalam format JSON (`youtube_data.json`) untuk analisis lebih lanjut.

## Struktur Output (`youtube_data.json`)
Data disimpan dalam format array objek, di mana setiap objek berisi:
- `video_url`: URL video YouTube.
- `metadata`: Objek berisi detail video tersebut.
- `comments`: Daftar (list) objek komentar yang berisi teks dan atribut komentar lainnya.

## Catatan Teknis
- Parameter `simulate: True` memastikan video tidak diunduh ke disk.
- Parameter `extract_comments: True` wajib diaktifkan untuk mengambil data komentar.
- Skrip menggunakan penanganan kesalahan (`try-except`) per video agar proses tetap berjalan meskipun satu video gagal diproses.

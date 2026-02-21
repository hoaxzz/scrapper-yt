# Ringkasan Hasil Scraping YouTube

Laporan ini menyajikan ringkasan data yang telah dikumpulkan menggunakan `youtube_scraper.py`.

## Informasi Umum
- **Kata Kunci Pencarian**: "fresh graduate pencari kerja"
- **File Output**: `youtube_data.json`
- **Waktu Ekstraksi**: 2026-02-15

## Statistik Data
- **Total Video yang Diproses**: 481 Video
- **Total Komentar yang Diekstrak**: 48.937 Komentar
- **Cakupan Data**: Metadata Video & Komentar Publik.

## Analisis Sampel Data
Berdasarkan tinjauan awal pada `youtube_data.json`, berikut adalah beberapa video utama yang relevan:

1. **Video: "4 HAL HARUS FRESH GRADUATE LAKUKAN | Tips Melamar Kerja"**
   - **Channel**: Rembrant Shella
   - **Views**: 6.810
   - **Likes**: 215
   - **Komentar**: Berisi diskusi tentang pembuatan CV, pengalaman mencari kerja (misal: butuh 8 bulan), dan tantangan melamar di perusahaan besar seperti KAI.

2. **Video: "Fresh Graduate, Bingung Harus Ngapain? | #JadiGini eps. 2"**
   - **Channel**: Sherly Annavita Rahmi
   - **Views**: 88.907
   - **Likes**: 5.109
   - **Komentar**: Sangat aktif, dengan 312 komentar yang membahas tentang kegalauan setelah lulus, persaingan dengan angkatan baru, dan sistem pendidikan yang sering mencetak "robot industri".

## Observasi Sentimen & Isu Utama
Dari data komentar yang diekstrak, terdapat beberapa tren utama:
- **Kecemasan (Anxiety)**: Banyak fresh graduate merasa tertekan ("sumpek", "mau mati") karena belum mendapatkan pekerjaan meskipun sudah berbulan-bulan lulus.
- **Kritik Sistem**: Komentar mengenai kurikulum kampus yang dirasa kurang sinkron dengan kebutuhan industri yang meminta pengalaman 2-3 tahun untuk posisi entry-level.
- **Dukungan Komunitas**: Adanya saling menyemangati antar sesama lulusan baru di kolom komentar.

## Kesimpulan
Data ini sangat kaya akan informasi mengenai kondisi psikologis dan kebutuhan nyata para pencari kerja lulusan baru di Indonesia. Format JSON yang dihasilkan sudah siap untuk diproses lebih lanjut menggunakan teknik **Sentiment Analysis** atau **Topic Modeling** untuk mengidentifikasi kebutuhan skill digital yang spesifik.

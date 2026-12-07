# Rancang Bangun Sistem Informasi Pemasaran Produk UMKM Berbasis Website dengan Fitur Rekomendasi Konten Promosi

**Raden Adi Pranata Setiawan**
Program Studi Teknik Informatika, Fakultas Teknik, Universitas Islam Madura, Pamekasan, Indonesia
Email: adipranatasetiawan9@users.noreply.github.com

## Abstrak
Pelaku Usaha Mikro, Kecil, dan Menengah (UMKM) kerap menghadapi kendala dalam memperluas jangkauan pemasaran digital, mengelola stok serta transaksi pesanan secara terstruktur, dan menyusun materi promosi yang konsisten untuk media sosial. Penelitian ini bertujuan merancang dan membangun sistem informasi pemasaran produk UMKM berbasis website yang terintegrasi dengan fitur rekomendasi konten promosi otomatis berbasis templat. Metode pengembangan perangkat lunak menggunakan pendekatan perancangan terstruktur berbasis antarmuka responsif Bootstrap 5, logika JavaScript modular, serta layanan Firebase Authentication dan Cloud Firestore sebagai basis data waktu nyata (*real-time*). Berdasarkan tinjauan literatur sistematis (*Systematic Literature Review*) terhadap penelitian pemasaran digital UMKM periode 2020–2026, integrasi katalog daring dengan alat bantu penyusunan materi promosi dibutuhkan untuk meningkatkan efisiensi operasional penjual. Pengujian fungsional dilakukan menggunakan metode *Black-Box Testing* pada 16 skenario pengujian untuk peran pengunjung, pembeli, dan administrator dengan tingkat keberhasilan 100%. Evaluasi penerimaan pengguna melalui *User Acceptance Testing* (UAT) terhadap 10 responden menghasilkan skor kelayakan sebesar 72,15% yang termasuk dalam kategori layak digunakan sebagai media pemasaran produk UMKM.

**Kata Kunci:** *Black-Box Testing*, E-Commerce, Firebase, Konten Promosi, Sistem Informasi, UMKM, *User Acceptance Testing*.

---

## 1. Pendahuluan
Perkembangan teknologi informasi mendorong pelaku Usaha Mikro, Kecil, dan Menengah (UMKM) untuk bertransformasi dari pola pemasaran konvensional menuju ekosistem perdagangan elektronik (*e-commerce*) berbasis website [1]. Meskipun demikian, hasil tinjauan literatur sistematis (*Systematic Literature Review*) pada sejumlah penelitian pengembangan sistem informasi UMKM menunjukkan tiga permasalahan utama yang masih sering ditemui di lapangan. Pertama, pengelolaan katalog produk, pembaruan ketersediaan stok, dan pencatatan pesanan pelanggan masih dilakukan secara manual melalui aplikasi pesan instan sehingga rentan menimbulkan kesalahan pencatatan [2]. Kedua, pelaku UMKM memiliki keterbatasan waktu dan keterampilan penyusunan naskah pemasaran (*copywriting*) untuk mempromosikan produk ke kanal media sosial [3]. Ketiga, keterbatasan infrastruktur perangkat keras membuat pelaku usaha membutuhkan aplikasi berbasis web yang ringan, responsif, dan dapat dikelola langsung melalui perangkat telepon pintar (*smartphone*) [4].

Penelitian terdahulu telah mengkaji perancangan website pemasaran produk UMKM untuk memperluas akses informasi produk kepada konsumen [1], [4]. Studi lain menerapkan autentikasi pengguna, keranjang belanja, dan manajemen transaksi dalam website *e-commerce* guna menggantikan alur pemesanan manual [2]. Sementara itu, kajian pemanfaatan templat desain digital membuktikan bahwa penyediaan kerangka materi promosi terstruktur membantu pelaku UMKM menghasilkan konten pemasaran yang lebih konsisten [3]. Namun, sebagian besar sistem tersebut masih memisahkan antara pengelolaan transaksi *e-commerce* dan penyusunan materi promosi produk dalam satu alur kerja terpadu.

Berdasarkan celah penelitian tersebut, penelitian ini merancang dan mengimplementasikan sistem informasi pemasaran produk UMKM berbasis website bernama **UMKM Promo** dengan fitur rekomendasi konten promosi berbasis templat (judul promosi, *caption*, dan tagar otomatis berdasarkan data produk). Sistem dibangun menggunakan arsitektur aplikasi web ringan dengan Bootstrap 5, JavaScript modular, serta Firebase Authentication dan Cloud Firestore guna mendukung autentikasi akun, keranjang belanja, penggunaan kode voucher, pembayaran QRIS dengan unggah bukti bayar, pengelolaan retur, hingga pelaporan penjualan berkala beserta ekspor data CSV. Evaluasi sistem dilakukan melalui pengujian fungsional *Black-Box Testing* dan pengukuran penerimaan pengguna menggunakan *User Acceptance Testing* (UAT) [5].

---

## 2. Metode Penelitian
Penelitian ini dilaksanakan melalui empat tahapan terstruktur, yaitu studi literatur sistematis (*Systematic Literature Review*), perancangan arsitektur sistem, implementasi perangkat lunak, dan pengujian sistem.

### 2.1 Studi Literatur Sistematis (*Systematic Literature Review*)
Tahap *Systematic Literature Review* (SLR) diterapkan untuk merumuskan kebutuhan fungsional sistem berdasarkan bukti empiris penelitian terdahulu pada rentang tahun 2020–2026. Protokol SLR disusun melalui tiga pertanyaan penelitian (*Research Questions*): (1) bagaimana arsitektur sistem informasi pemasaran berbasis web yang efektif bagi UMKM, (2) bagaimana fitur rekomendasi konten promosi membantu penyusunan materi pemasaran digital, serta (3) bagaimana tingkat kelayakan sistem berdasarkan pengujian *Black-Box Testing* dan *User Acceptance Testing* (UAT). Kriteria inklusi mencakup artikel jurnal terindeks yang membahas sistem informasi pemasaran UMKM, *e-commerce* berbasis web, dan evaluasi kelayakan aplikasi, sedangkan artikel non-perancangan sistem maupun publikasi duplikat dieksklusi.

### 2.2 Perancangan Sistem
Arsitektur aplikasi **UMKM Promo** dirancang menggunakan pola aplikasi web satu halaman (*Single-Page Application* ringan) yang dioptimalkan agar dapat diakses melalui peramban seluler maupun desktop. Struktur data pada Cloud Firestore dibagi menjadi empat koleksi utama, yaitu `products` (data produk, harga, kategori, dan stok waktu nyata), `orders` (riwayat transaksi, metode pembayaran QRIS, bukti bayar, status pengiriman, dan pengajuan retur), `chats` (pesan langsung antara pembeli dan penjual), serta `sales` (arsip laporan penjualan berkala).

### 2.3 Metode Pengujian
Evaluasi kualitas perangkat lunak dilakukan melalui dua pendekatan:
1. ***Black-Box Testing*:** Menguji kesesuaian keluaran setiap fungsi antarmuka pada 16 skenario pengujian yang mencakup peran pengunjung, pembeli, dan administrator tanpa memeriksa struktur kode internal.
2. ***User Acceptance Testing* (UAT):** Mengukur tingkat penerimaan dan kemudahan penggunaan sistem oleh pengguna akhir melalui kuesioner terstruktur yang disebarkan kepada 10 responden.

---

## 3. Hasil dan Pembahasan

### 3.1 Implementasi Antarmuka dan Fitur Utama
Sistem informasi pemasaran **UMKM Promo** berhasil diimplementasikan menggunakan HTML5, Bootstrap 5, dan JavaScript modular (ES Modules) dengan layanan Firebase Authentication serta Cloud Firestore, dan dipublikasikan secara daring melalui GitHub Pages. Fungsionalitas sistem terbagi ke dalam tiga hak akses utama:
1. **Peran Pengunjung:** Dapat menjelajahi katalog 30 produk UMKM khas Madura beserta foto asli, harga, dan ketersediaan stok; melakukan pencarian kata kunci, penyaringan kategori, dan pengurutan harga; melihat rincian ulasan pembeli; serta menggunakan fitur **Rekomendasi Konten Promosi** untuk menghasilkan draf judul promosi, *caption*, dan tagar media sosial secara otomatis berdasarkan data produk terpilih.
2. **Peran Pembeli:** Dapat melakukan pendaftaran akun, masuk (*login*), pengaturan ulang kata sandi melalui surel (*email*), pengelolaan keranjang belanja dengan dukungan kode voucher diskon, proses *checkout* beserta alamat pengiriman, pembayaran QRIS dengan unggah bukti bayar, pemantauan status pesanan, pengajuan retur, hingga komunikasi langsung dengan penjual melalui fitur obrolan (*chat*).
3. **Peran Administrator (Pemilik Toko):** Dapat mengelola data produk (tambah, ubah, dan sembunyikan produk), memperbarui stok secara langsung, mengatur kode voucher, memverifikasi pesanan masuk beserta bukti pembayaran, memproses pengajuan retur, serta mengunduh laporan penjualan berkala dalam format CSV.

### 3.2 Hasil Pengujian *Black-Box Testing*
Pengujian fungsional dilakukan pada 16 skenario utama untuk memastikan seluruh alur kerja berjalan sesuai rancangan. Ringkasan hasil pengujian ditampilkan pada Tabel 1.

| No | Modul Pengujian | Skenario Uji | Hasil yang Diharapkan | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Katalog Produk | Pencarian, filter kategori, dan urut harga | Daftar produk tampil sesuai kriteria filter | Valid |
| 2 | Rekomendasi Konten | Memilih produk dan membuat templat promosi | Judul, *caption*, dan tagar terbentuk otomatis | Valid |
| 3 | Autentikasi Akun | Daftar akun baru, masuk, dan lupa kata sandi | Sesi pengguna aktif dan tautan reset terkirim | Valid |
| 4 | Keranjang & Voucher | Menambah jumlah beli dan menerapkan voucher | Total belanja terhitung otomatis sesuai diskon | Valid |
| 5 | *Checkout* & QRIS | Mengisi alamat dan mengunggah bukti bayar | Data pesanan tersimpan ke koleksi `orders` | Valid |
| 6 | Komunikasi & Retur | Mengirim pesan *chat* dan mengajukan retur | Pesan dan status retur tampil waktu nyata | Valid |
| 7 | Manajemen Admin | Ubah stok, verifikasi bayar, dan ekspor CSV | Stok diperbarui dan berkas CSV terunduh | Valid |

Berdasarkan hasil pengujian keseluruhan pada 16 skenario, tingkat keberhasilan fungsional sistem mencapai 100% tanpa ditemukan galat kritis pada alur transaksi maupun sinkronisasi basis data.

### 3.3 Hasil Evaluasi *User Acceptance Testing* (UAT)
Evaluasi UAT dilakukan terhadap 10 responden untuk menilai kemudahan navigasi, kejelasan informasi katalog, manfaat fitur rekomendasi konten promosi, serta kelancaran alur pemesanan. Rekapitulasi skor penilaian menghasilkan persentase kelayakan rata-rata sebesar **72,15%** yang berada pada kategori **Layak** (rentang 61%–80%). Hasil ini sejalan dengan temuan studi evaluasi sistem *e-commerce* UMKM terdahulu [2], [5] yang menunjukkan bahwa integrasi katalog digital dan kemudahan transaksi meningkatkan penerimaan pengguna, sementara catatan masukan responden menjadi acuan penyempurnaan antarmuka berbasis Bootstrap 5 dan kelengkapan pelaporan penjualan.

---

## 4. Kesimpulan
Sistem informasi pemasaran produk UMKM berbasis website (**UMKM Promo**) dengan fitur rekomendasi konten promosi berhasil dirancang, dibangun, dan diimplementasikan menggunakan arsitektur ringan berbasis Bootstrap 5, JavaScript modular, serta Firebase Authentication dan Cloud Firestore. Hasil pengujian fungsional *Black-Box Testing* pada 16 skenario menunjukkan tingkat keberhasilan 100%, sedangkan evaluasi *User Acceptance Testing* (UAT) dari 10 responden memperoleh skor kelayakan sebesar 72,15% dengan kategori layak. Integrasi katalog daring, pengelolaan pesanan terstruktur, dan generator konten promosi berbasis templat terbukti membantu pelaku UMKM mengelola pemasaran digital secara terpadu. Pengembangan selanjutnya dapat diarahkan pada integrasi gerbang pembayaran otomatis (*payment gateway*) serta perluasan jumlah responden UAT pada berbagai sektor UMKM.

---

## Daftar Pustaka
[1] R. Hanum, D. H. Fachrudin, dan C. Rohyana, "Rancang Bangun Sistem Informasi UMKM Berbasis Web untuk Promosi Digital Menggunakan Metode Rapid Application Development (RAD)," *MALCOM: Indonesian Journal of Machine Learning and Computer Science*, vol. 6, no. 1, hlm. 314–323, Jan. 2026, doi: 10.57152/malcom.v6i1.2421.
[2] H. Yakub, B. Daniawan, A. Wijaya, dan L. Damayanti, "Sistem Informasi E-Commerce Berbasis Website Dengan Metode Pengujian User Acceptance Testing," *JSITIK: Jurnal Sistem Informasi dan Teknologi Informasi Komputer*, vol. 2, no. 2, hlm. 113–127, Jun. 2024, doi: 10.53624/jsitik.v2i2.362.
[3] Nungsiyati, E. Febriyani, S. Mukodimah, dan M. Muslihudin, "Sistem Informasi Pemasaran Produk UMKM Berbasis Website," *Jurnal TAM (Technology Acceptance Model)*, vol. 15, no. 1, hlm. 74–82, Jul. 2024.
[4] I. D. Perwitasari dkk., "Web-Based MSMEs Promotion Catalog System Design using Agile Scrum," *JIMAT*, vol. 4, no. 4, doi: 10.47065/jimat.v4i4.407.
[5] A. Pratama, *Sistem Informasi Penjualan Produk UMKM Berbasis Website*, Naskah Publikasi Teknik Informatika, Universitas Muhammadiyah Surakarta, 2023.

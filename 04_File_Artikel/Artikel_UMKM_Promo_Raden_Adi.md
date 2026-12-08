# Rancang Bangun Sistem Informasi Pemasaran Produk UMKM Berbasis Website dengan Fitur Rekomendasi Konten Promosi

**Raden Adi Pranata Setiawan**  
Program Studi Teknik Informatika, Fakultas Teknik, Universitas Islam Madura, Pamekasan, Indonesia  
Email: adipranatasetiawan9@gmail.com  

---

## Abstrak
Pelaku Usaha Mikro, Kecil, dan Menengah (UMKM) umumnya menghadapi kendala dalam memperluas jangkauan pemasaran digital, mengelola ketersediaan stok secara akurat, serta menyusun materi promosi produk yang menarik secara konsisten. Penelitian ini bertujuan merancang, membangun, dan mengevaluasi sistem informasi pemasaran produk UMKM berbasis website yang dilengkapi modul rekomendasi templat konten promosi otomatis guna mendukung digitalisasi penjualan dan promosi usaha kecil. Pengembangan sistem menerapkan pendekatan rekayasa perangkat lunak terstruktur dengan arsitektur web responsif berbasis HTML5, Bootstrap 5, JavaScript ES Modules, serta layanan autentikasi dan basis data waktu nyata Cloud Firestore. Evaluasi sistem dilaksanakan melalui dua tahapan pengujian, yaitu pengujian Alpha menggunakan metode *Black-Box Testing* pada 16 skenario fungsional lintas peran (pengunjung, pembeli, dan administrator) serta pengujian Beta menggunakan metode *User Acceptance Testing* (UAT) dengan kuesioner skala Likert lima tingkat kepada 10 responden berdasarkan aspek *Learnability*, *Efficiency*, *Memorability*, *Errors*, dan *Satisfaction*. Hasil pengujian Alpha menunjukkan tingkat keberhasilan fungsional sebesar 100% (16 dari 16 skenario berjalan valid), sedangkan hasil UAT memperoleh skor kelayakan rata-rata sebesar 72,15% yang termasuk dalam kategori Baik atau Layak (rentang interval 60%–79,99%). Sistem ini terbukti mampu menyederhanakan proses pembuatan naskah promosi produk sekaligus mengintegrasikan alur transaksi daring dan pencatatan laporan penjualan UMKM.

**Kata Kunci:** *Black-Box Testing*; Cloud Firestore; Konten Promosi; Pemasaran UMKM; *User Acceptance Testing*

---

## Abstract
*Micro, Small, and Medium Enterprises (MSMEs) frequently encounter operational barriers in expanding digital marketing reach, maintaining accurate real-time inventory records, and consistently producing engaging promotional copy. This study aims to design, develop, and evaluate a web-based MSME product marketing information system integrated with an automated promotional content recommendation module to support digital sales and product promotion. The system was engineered using a structured software development approach utilizing responsive web technologies (HTML5, Bootstrap 5, and JavaScript ES Modules) paired with cloud-based authentication and real-time Cloud Firestore database synchronization. System evaluation was conducted in two stages: Alpha testing using the Black-Box method across 16 functional scenarios covering guest, buyer, and administrator roles, and Beta testing using User Acceptance Testing (UAT) with a five-point Likert scale questionnaire administered to 10 respondents across Learnability, Efficiency, Memorability, Errors, and Satisfaction dimensions. Alpha testing achieved a 100% functional validity rate (16 out of 16 scenarios passed), while Beta UAT yielded an average usability acceptance score of 72.15%, falling into the Good or Feasible category (60%–79.99% interval). The proposed system effectively streamlines promotional text generation while integrating end-to-end online ordering and sales reporting for MSMEs.*

**Keywords:** *Black-Box Testing*; Cloud Firestore; MSME Marketing; Promotional Content; *User Acceptance Testing*

---

## I. PENDAHULUAN

Perkembangan teknologi informasi dan internet telah mengubah pola transaksi perdagangan dari model konvensional menuju ekosistem perdagangan elektronik (*e-commerce*) yang dapat diakses kapan saja dan dari mana saja [2]. Bagi pelaku Usaha Mikro, Kecil, dan Menengah (UMKM), pemanfaatan sistem informasi berbasis website menjadi instrumen strategis untuk memperluas jangkauan pasar, mempercepat pelayanan pemesanan, serta meningkatkan daya saing produk lokal di tengah persaingan pasar digital [1], [3]. Namun, praktik pemasaran di lapangan menunjukkan bahwa banyak pelaku UMKM masih mengandalkan pencatatan manual dan promosi tidak terstruktur melalui pesan singkat, sehingga informasi ketersediaan stok sering tidak sinkron dan penyusunan kalimat promosi membutuhkan waktu lama.

Sejumlah penelitian terdahulu telah mengkaji pengembangan sistem informasi pemasaran dan penjualan berbasis web bagi UMKM. Hanum dkk. [1] merancang sistem informasi UMKM berbasis web untuk promosi digital menggunakan metode *Rapid Application Development* (RAD) yang tervalidasi melalui pengujian *Black-Box* dan *User Acceptance Testing* (UAT). Nungsiyati dkk. [3] mengembangkan sistem informasi pemasaran produk UMKM berbasis website yang menampilkan ketersediaan stok dan ulasan pelanggan guna meningkatkan kepercayaan pembeli. Perwitasari dkk. [4] membangun sistem katalog promosi UMKM berbasis web yang responsif pada perangkat seluler sehingga memudahkan pelaku usaha mengelola etalase digital. Sementara itu, Pratama [5] merancang sistem informasi penjualan UMKM dengan alur keranjang belanja, *checkout*, dan unggah bukti pembayaran untuk menggantikan pencatatan transaksi manual, dan Yakub dkk. [2] menekankan pentingnya kombinasi pengujian Alpha (*Black-Box*) dan Beta (UAT) berbasis lima indikator kegunaan untuk menjamin kesesuaian sistem dengan kebutuhan pengguna akhir.

Berdasarkan tinjauan literatur sistematis (*Systematic Literature Review*) terhadap studi-studi tersebut, ditemukan kesenjangan (*research gap*) bahwa sistem *e-commerce* UMKM yang ada umumnya berfokus pada katalog produk dan pencatatan transaksi semata, tetapi belum menyediakan modul terintegrasi yang membantu pelaku UMKM menghasilkan templat judul, deskripsi persuasif, dan tagar promosi secara otomatis dari atribut produk yang tersedia. Oleh karena itu, penelitian ini bertujuan merancang dan membangun sistem informasi pemasaran produk UMKM berbasis website dengan fitur rekomendasi konten promosi otomatis, serta mengevaluasi keandalan fungsional dan tingkat penerimaan penggunanya secara kuantitatif.

---

## II. METODE

### A. Tahapan Pengembangan Sistem
Penelitian ini menggunakan pendekatan rekayasa perangkat lunak terstruktur melalui empat tahapan utama yang saling berkesinambungan:
1. **Analisis Kebutuhan dan Tinjauan Literatur:** Mengidentifikasi kebutuhan fungsional tiga aktor utama sistem (pengunjung umum, pembeli terdaftar, dan administrator UMKM) serta memetakan fitur pembeda berdasarkan kajian pustaka [1]–[5].
2. **Perancangan Arsitektur dan Basis Data:** Merancang antarmuka responsif berbasis perangkat seluler (*mobile-first*) serta struktur koleksi dokumen pada basis data awan (*cloud database*) yang mencakup entitas produk, pengguna, keranjang belanja, pesanan, kupon diskon, pesan obrolan, dan pengajuan retur.
3. **Implementasi Sistem:** Mengembangkan aplikasi web menggunakan HTML5, Bootstrap 5, dan JavaScript ES Modules yang terhubung dengan layanan Firebase Authentication untuk manajemen hak akses serta Cloud Firestore untuk sinkronisasi data stok dan transaksi secara waktu nyata (*real-time*). Pada modul promosi, sistem menyusun rekomendasi naskah promosi otomatis berdasarkan nama produk, kategori, harga, dan keunggulan produk agar siap disalin ke media sosial.
4. **Pengujian dan Evaluasi:** Menguji kelayakan sistem menggunakan metode pengujian Alpha (*Black-Box Testing*) dan pengujian Beta (*User Acceptance Testing*) sebagaimana diterapkan pada evaluasi sistem perdagangan elektronik [2].

### B. Formulasi Pengujian Penerimaan Pengguna (UAT)
Pengujian Beta menggunakan instrumen kuesioner skala Likert lima tingkat (nilai 5 untuk Sangat Setuju hingga nilai 1 untuk Sangat Tidak Setuju) yang disusun berdasarkan lima dimensi kualitas kegunaan perangkat lunak, yaitu *Learnability* (kemudahan dipelajari), *Efficiency* (kecepatan penyelesaian tugas), *Memorability* (kemudahan diingat), *Errors* (ketahanan dan pemulihan dari kesalahan), serta *Satisfaction* (kepuasan keseluruhan pengguna) [2].

Perhitungan skor setiap butir pertanyaan ($Qn$) dan persentase kelayakan keseluruhan ($P$) mengacu pada Persamaan (1) dan Persamaan (2) [2]:

$$Qn = \sum_{i=1}^{5} F(i) \times \text{scale}(i) \qquad (1)$$

$$P = \frac{\text{Total } Qn}{N \times 5} \times 100\% \qquad (2)$$

dengan $Qn$ menyatakan total skor pada pertanyaan ke-$n$, $F(i)$ merupakan frekuensi jawaban responden pada skala ke-$i$, $\text{scale}(i)$ adalah bobot nilai skala Likert ($1$ sampai $5$), dan $N$ menyatakan jumlah total responden. Nilai persentase akhir kemudian diinterpretasikan menggunakan kriteria interval penilaian pada Tabel 1 [2].

**Tabel 1. Kriteria Interval Persentase Penilaian UAT [2]**

| Rentang Persentase (%) | Kategori Kelayakan |
| :---: | :--- |
| 0,00% – 19,99% | Sangat Tidak Baik / Tidak Layak |
| 20,00% – 39,99% | Kurang Baik / Kurang Layak |
| 40,00% – 59,99% | Netral / Cukup Layak |
| 60,00% – 79,99% | Baik / Layak |
| 80,00% – 100,00% | Sangat Baik / Sangat Layak |

---

## III. HASIL DAN PEMBAHASAN

### A. Hasil Implementasi Sistem
Sistem informasi pemasaran produk UMKM berhasil diimplementasikan dalam bentuk aplikasi web responsif yang dapat diakses melalui peramban ponsel pintar maupun komputer desktop. Sistem menyediakan katalog berisi 30 produk UMKM beserta informasi kategori, harga, deskripsi rinci, dan indikator jumlah stok yang diperbarui secara otomatis setiap kali transaksi diverifikasi.

Fitur utama yang membedakan sistem ini adalah modul **Rekomendasi Konten Promosi**, yang secara otomatis menghasilkan variasi judul penawaran, narasi promosi persuasif, dan rekomendasi tagar relevan berdasarkan data produk terpilih sehingga pelaku UMKM dapat langsung menyalin dan membagikan materi promosi ke kanal pemasaran digital. Pada sisi transaksi, sistem menyediakan keranjang belanja, validasi kode kupon diskon, pembayaran melalui kode QRIS beserta fitur unggah bukti pembayaran, komunikasi obrolan waktu nyata antara pembeli dan penjual, pengajuan retur pesanan, serta dasbor administrator untuk verifikasi pembayaran dan ekspor laporan penjualan dalam format CSV.

### B. Hasil Pengujian Alpha (*Black-Box Testing*)
Pengujian Alpha dilakukan untuk memverifikasi kesesuaian fungsional setiap modul sistem terhadap spesifikasi kebutuhan tanpa meninjau struktur kode internal. Sebanyak 16 skenario pengujian dijalankan yang mencakup seluruh hak akses pengguna, sebagaimana dirangkum pada Tabel 2.

**Tabel 2. Ringkasan Hasil Pengujian Alpha (*Black-Box Testing*)**

| No | Modul yang Diuji | Skenario Pengujian | Hasil yang Diharapkan | Status |
| :---: | :--- | :--- | :--- | :---: |
| 1 | Katalog Produk | Menampilkan daftar produk dan filter kategori | Produk tampil sesuai kategori beserta stok aktif | Valid |
| 2 | Pencarian Produk | Mencari produk berdasarkan kata kunci nama | Sistem menyaring produk yang relevan secara langsung | Valid |
| 3 | Rekomendasi Promosi | Memilih produk untuk dibuatkan naskah promosi | Sistem menghasilkan judul, narasi, dan tagar siap salin | Valid |
| 4 | Registrasi Akun | Pendaftaran akun pembeli baru melalui formulir | Akun tersimpan pada sistem autentikasi dan masuk ke beranda | Valid |
| 5 | Validasi Akun Ganda | Mendaftar ulang menggunakan alamat surel terdaftar | Sistem menolak pendaftaran dan menampilkan pesan galat | Valid |
| 6 | Autentikasi Masuk | Masuk ke sistem sebagai pembeli maupun administrator | Pengguna diarahkan ke dasbor sesuai peran masing-masing | Valid |
| 7 | Keranjang Belanja | Menambah produk dan mengubah kuantitas pesanan | Sub-total tagihan dihitung otomatis sesuai jumlah barang | Valid |
| 8 | Validasi Stok Habis | Memesan produk melebihi ketersediaan stok | Sistem mencegah pemesanan dan memberi peringatan stok | Valid |
| 9 | Kode Kupon Diskon | Memasukkan kode kupon promosi pada halaman keranjang | Potongan harga diterapkan otomatis pada total tagihan | Valid |
| 10 | *Checkout* & QRIS | Membuat pesanan dan mengunggah bukti pembayaran | Status pesanan tercatat menunggu verifikasi administrator | Valid |
| 11 | Obrolan Waktu Nyata | Mengirim pesan antara pembeli dan penjual | Pesan terkirim dan tampil langsung tanpa memuat ulang laman | Valid |
| 12 | Pengajuan Retur | Pembeli mengajukan pengembalian pesanan bermasalah | Permintaan retur masuk ke daftar pantauan administrator | Valid |
| 13 | Manajemen Produk | Administrator menambah, mengubah, dan menghapus produk | Perubahan data produk langsung tersinkronisasi ke katalog | Valid |
| 14 | Verifikasi Pembayaran | Administrator menyetujui bukti bayar pesanan | Status pesanan berubah lunas dan stok produk berkurang | Valid |
| 15 | Manajemen Kupon | Administrator membuat dan menonaktifkan kode promo | Kupon aktif dapat digunakan pembeli saat *checkout* | Valid |
| 16 | Ekspor Laporan CSV | Administrator mengunduh rekapitulasi transaksi | Berkas CSV terunduh berisi rincian pesanan terverifikasi | Valid |

Berdasarkan Tabel 2, seluruh 16 skenario pengujian fungsional memperoleh status **Valid (100%)**, yang membuktikan bahwa logika bisnis, validasi masukan, dan sinkronisasi basis data berjalan sesuai rancangan.

### C. Hasil Pengujian Beta (*User Acceptance Testing*) dan Pembahasan Kritis
Pengujian Beta melibatkan 10 responden yang terdiri atas pelaku usaha mikro dan calon pengguna aplikasi untuk mengevaluasi kemudahan penggunaan sistem secara langsung. Hasil rekapitulasi kuesioner UAT pada kelima dimensi kegunaan disajikan pada Tabel 3.

**Tabel 3. Rekapitulasi Hasil Pengujian *User Acceptance Testing* (UAT)**

| Dimensi Pengujian | Indikator Penilaian | Persentase Skor (%) | Kategori |
| :--- | :--- | :---: | :---: |
| *Learnability* | Kemudahan memahami alur navigasi dan fitur katalog | 74,00% | Baik / Layak |
| *Efficiency* | Kecepatan menyusun konten promosi dan proses pemesanan | 72,00% | Baik / Layak |
| *Memorability* | Kemudahan mengingat letak menu pengelolaan dan transaksi | 71,50% | Baik / Layak |
| *Errors* | Kejelasan pesan peringatan dan pencegahan kesalahan input | 70,25% | Baik / Layak |
| *Satisfaction* | Kepuasan tampilan visual dan manfaat fitur rekomendasi promosi | 73,00% | Baik / Layak |
| **Rata-rata Keseluruhan** | **Tingkat Penerimaan Pengguna Akhir** | **72,15%** | **Baik / Layak** |

Merujuk pada kriteria interval pada Tabel 1, skor rata-rata UAT sebesar **72,15%** menempatkan sistem dalam kategori **Baik / Layak** (rentang 60%–79,99%) [2]. Apabila dibandingkan secara kritis dengan studi terdahulu—seperti Yakub dkk. [2] yang memperoleh skor UAT 92,3%, Syahputri dan Anggoro [6] sebesar 85,4%, serta Romadiana dkk. [7] sebesar 83,86%—capaian skor 72,15% pada penelitian ini berada pada tingkat kelayakan menengah ke atas dan menunjukkan ruang penyempurnaan yang terukur.

Secara analitis, perbedaan capaian skor tersebut dipengaruhi oleh tiga faktor empiris di lapangan, sejalan dengan temuan Suman dan Sahibuddin [8] mengenai tantangan UAT pada pengguna dengan tingkat literasi digital yang beragam:
1. **Kepadatan Alur Multi-Peran pada Layar Seluler:** Sistem ini mengintegrasikan fitur katalog, generator konten promosi, kupon diskon, hingga unggah bukti bayar QRIS dalam satu aplikasi web, sehingga responden yang baru pertama kali menggunakan sistem memerlukan waktu adaptasi pada tahap awal (*Learnability* 74,00% dan *Memorability* 71,50%).
2. **Verifikasi Pembayaran Semi-Manual:** Proses pembayaran QRIS masih mensyaratkan pengguna mengunggah tangkapan layar bukti transfer dan menunggu validasi manual oleh administrator, yang memengaruhi persepsi kecepatan transaksi (*Efficiency* 72,00%).
3. **Kebutuhan Panduan Interaktif Kontekstual:** Dimensi *Errors* memperoleh nilai terendah sebesar 70,25% karena pengguna pemula membutuhkan petunjuk langkah demi langkah (*onboarding tooltip*) saat mengisi parameter produk untuk menghasilkan konten promosi maupun saat mengajukan retur.

Temuan ini memberikan arah pengembangan konkret bagi penelitian selanjutnya, yaitu penambahan panduan interaktif bagi pengguna baru serta integrasi gerbang pembayaran otomatis (*payment gateway*) agar proses verifikasi transaksi berlangsung seketika tanpa intervensi manual administrator.

---

## IV. KESIMPULAN

Sistem informasi pemasaran produk UMKM berbasis website dengan fitur rekomendasi konten promosi telah berhasil dirancang, dibangun, dan diuji coba. Pengujian Alpha menggunakan metode *Black-Box Testing* pada 16 skenario lintas peran menghasilkan tingkat validitas fungsional sebesar 100%, yang memastikan seluruh fitur katalog, generator templat promosi, keranjang belanja, kupon diskon, *checkout* QRIS, obrolan waktu nyata, retur, dan ekspor laporan CSV bekerja sesuai spesifikasi. Pengujian Beta melalui *User Acceptance Testing* kepada 10 responden menghasilkan skor penerimaan rata-rata sebesar 72,15% yang masuk dalam kategori Baik atau Layak. Untuk meningkatkan skor penerimaan pengguna pada pengembangan berikutnya, disarankan penambahan fitur panduan interaktif pada antarmuka pengguna pemula serta integrasi pembayaran otomatis guna mempercepat proses konfirmasi pesanan.

---

## DAFTAR PUSTAKA

[1] R. Hanum, D. H. Fachrudin, dan C. Rohyana, "Rancang Bangun Sistem Informasi UMKM Berbasis Web untuk Promosi Digital Menggunakan Metode Rapid Application Development (RAD)," *MALCOM: Indonesian Journal of Machine Learning and Computer Science*, vol. 6, no. 1, hlm. 314–323, Jan. 2026, doi: 10.57152/malcom.v6i1.2421.  
[2] H. Yakub, B. Daniawan, A. Wijaya, dan L. Damayanti, "Sistem Informasi E-Commerce Berbasis Website Dengan Metode Pengujian User Acceptance Testing," *JSITIK: Jurnal Sistem Informasi dan Teknologi Informasi Komputer*, vol. 2, no. 2, hlm. 113–127, Jun. 2024, doi: 10.53624/jsitik.v2i2.362.  
[3] Nungsiyati, E. Febriyani, S. Mukodimah, dan M. Muslihudin, "Sistem Informasi Pemasaran Produk UMKM Berbasis Website," *Jurnal TAM (Technology Acceptance Model)*, vol. 15, no. 1, hlm. 74–82, Jul. 2024.  
[4] I. D. Perwitasari dkk., "Web-Based MSMEs Promotion Catalog System Design using Agile Scrum," *JIMAT*, vol. 4, no. 4, doi: 10.47065/jimat.v4i4.407.  
[5] A. Pratama, *Sistem Informasi Penjualan Produk UMKM Berbasis Website*, Naskah Publikasi Teknik Informatika, Universitas Muhammadiyah Surakarta, 2023.  
[6] A. N. Syahputri dan D. A. Anggoro, "Penerapan Sistem Informasi Penjualan Dengan Platform E-Commerce Pada Perusahaan Daerah Apotek Sari Husada Demak," *SINTECH (Science and Information Technology Journal)*, vol. 3, no. 1, hlm. 58–69, 2020, doi: 10.31598/sintechjournal.v3i1.540.  
[7] P. Romadiana, S. Lusa, L. I. Sari, D. Wahyuningsih, E. Helmud, dan T. Sugihartono, "E-Commerce Portal as Promotion Media and Market Place by Adopting Business Model Innovation for SMEs," *2020 8th Int. Conf. Cyber IT Serv. Manag. (CITSM)*, hlm. 3–8, 2020, doi: 10.1109/CITSM50537.2020.9268787.  
[8] R. Suman dan S. Sahibuddin, "User acceptance testing in mobile health applications: An overview and the Challenges," *ACM Int. Conf. Proceeding Ser.*, vol. Part F1483, hlm. 145–149, 2019, doi: 10.1145/3322645.3322670.  

# Alih Aksara Bali

Kode sumber situs **[aksara.terus.in/bali](https://aksara.terus.in/bali/)**: alat gratis untuk menulis aksara Bali.

- **Alih aksara**: ubah tulisan Latin ke aksara Bali dan sebaliknya. Ejaan Latin bahasa Bali (e = pepet, é = taling, o = taling tedung), ditambah huruf Kawi dan Sanskerta: `dh bh th kh` → da madu, ba kembang, ta tawa, ka mahaprana; ā ī ū ṛ ś ṣ ṭ ḍ ṇ lewat tombol atau ketikan mudah (`.t` → ṭ, `sh` → ś). Gantungan, cecek, surang, bisah, dan adeg-adeg ditulis otomatis, Om menjadi ongkara, dan angka diapit carik. Bawaannya tanpa spasi seperti di lontar.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Bali, sisipkan gambar, lalu cetak atau simpan PDF.
- **Ungkapan**: ungkapan dan falsafah Bali dalam aksara Bali.
- **Tabel huruf**: wreastra, swalalita, swara, gantungan, pangangge, angka, dan tanda baca.

Aksara ditampilkan dengan font Noto Sans Balinese.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js`. `index.html` dibangun oleh `_alat/buat-bali.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi); ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.

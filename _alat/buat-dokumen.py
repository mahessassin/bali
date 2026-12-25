# Bangun ~/alih-aksara-bali/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Bali langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan gantungan, pangangge, dan angka berapit carik. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#efe8d4" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#15161c" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoSansBalinese-VF.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Bali';src:url('../fonts/NotoSansBalinese-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1B00-1B7F}")
# Palet lontar dan nila dari halaman alih aksara Bali
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#efe8d4,#15161c);--g1:light-dark(#c9b783,#545a7e);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#3d4e8e,#aab6ec);--aksen-ink:light-dark(#ffffff,#11131d);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f9f6ec,#121319);--card:light-dark(#fffdf6,#1b1c24);--ink:light-dark(#2a2618,#eeeadb);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#6e6750,#aca78f);--line:light-dark(#e7dfc6,#33354a);--hover:light-dark(#f3eedb,#252734);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2a2618,#f3efe2);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#ebe5d2,#0c0d12);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#25221a').replace('#c98a66', '#7b89bf').replace('#d9bba8', '#c3c9e3').replace('#f6ede6', '#f3eedb').replace('#55443a', '#5a5442')
# Metrik Noto Sans Balinese lebih tinggi daripada Kawi
for a, b in [(".cuplikan{display:none;font-family:'Aksara Kawi','Noto Sans Kawi',sans-serif;font-size:20px;line-height:2.15;", ".cuplikan{display:none;font-family:'Aksara Kawi','Noto Sans Kawi',sans-serif;font-size:20px;line-height:2.35;"),
             ('font-weight:600;line-height:1.9;margin:0 0 .35em;text-align:center}', 'font-weight:600;line-height:2.1;margin:0 0 .35em;text-align:center}'),
             ('font-weight:600;line-height:2;margin:.5em 0 .2em}', 'font-weight:600;line-height:2.2;margin:.5em 0 .2em}'),
             ('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.45;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.45;'),
             ('border-collapse:collapse;font-size:var(--ukuran);line-height:2.1;', 'border-collapse:collapse;font-size:var(--ukuran);line-height:2.3;'),
             ('.kertas figcaption .aks-teks{font-size:calc(var(--ukuran) * .72);line-height:2.1;', '.kertas figcaption .aks-teks{font-size:calc(var(--ukuran) * .72);line-height:2.3;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ᬩ</span><h1>Dokumen aksara Bali</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Tulisan baku seperti di lontar: kata disambung tanpa spasi, konsonan akhir kata disambung gantungan"')
HURUF = [('é', 'taling (ketik .e atau è juga bisa)'), ('ā', 'tedung (a panjang)'), ('ī', 'ulu sari (i panjang)'), ('ū', 'suku ilut (u panjang)'),
         ('ṛ', 'ra repa'), ('ṝ', 'ra repa panjang'), ('ḷ', 'la lenga'), ('ḹ', 'la lenga panjang'), ('ö', 'pepet tedung (pepet panjang)'), ('ṭ', 'ta latik'), ('ḍ', 'da murda'), ('ṇ', 'na rambat'),
         ('ś', 'sa saga'), ('ṣ', 'sa sapa'), ('ṁ', 'cecek'), ('ḥ', 'bisah')]
papan = ''.join(f'<button type="button" data-h="{h}" title="{t}" aria-label="Sisipkan {h}, {t}">{h}</button>' for h, t in HURUF)
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       f'      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf">{papan}'
       '<button type="button" data-h="^" class="tanda" title="Tanda aksara swara: letakkan di depan vokal, misalnya ^Indonésia" aria-label="Sisipkan tanda ^ untuk aksara swara">^ swara</button><button type="button" class="aks" data-h="᭚" title="panti" aria-label="Sisipkan panti">᭚</button><button type="button" class="aks" data-h="᭛" title="pamada" aria-label="Sisipkan pamada">᭛</button><button type="button" class="aks" data-h="᭜" title="windu" aria-label="Sisipkan windu">᭜</button><button type="button" class="aks" data-h="᭟᭜᭟" title="pasalinan" aria-label="Sisipkan pasalinan">᭟᭜᭟</button><button type="button" class="aks" data-h="᭠" title="pameneng" aria-label="Sisipkan pameneng">᭠</button><button type="button" class="aks" data-h="᭽" title="panti lantang" aria-label="Sisipkan panti lantang">᭽</button><button type="button" class="aks" data-h="᭾" title="pamada lantang" aria-label="Sisipkan pamada lantang">᭾</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>e</b> = pepet, <b>é</b> = taling, <b>o</b> = taling tedung. <b>dh bh th</b> → da madu, ba kembang, ta tawa. Beri <b>^</b> di depan vokal untuk aksara swara. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Pura Besakih"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Bali di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li><b>e</b> dibaca pepet seperti pada <i>keneh</i>, <b>é</b> taling seperti pada <i>méong</i>, dan <b>o</b> ditulis dengan taling tedung. Untuk é, pakai tombol <b>é</b> atau ketik .e atau è.</li>
      <li>Gabungan <b>dh bh th kh gh ph ch jh</b> menjadi aksara mahaprana: <i>dharma</i> → <span class="aks" data-aks="dharma"></span>, <i>Bhatara</i> → <span class="aks" data-aks="Bhatara"></span>. Huruf ā ī ū ṛ ś ṣ ṭ ḍ ṇ ada di papan huruf, atau ketik <b>.s .t .d .n .r</b>; <b>sh</b> menjadi ś.</li>
      <li>Gantungan, cecek, surang, dan bisah ditulis otomatis. Vokal di awal kata ditulis dengan ha; beri <b>^</b> di depan vokal untuk aksara swara: <b>^Indonésia</b> → <span class="aks" data-aks="^Indonésia"></span>. Kata <i>Om</i> ditulis dengan ongkara <span class="aks" data-aks="Om"></span>.</li>
      <li>Koma menjadi carik <span class="aks" data-aks=","></span> dan titik menjadi carik pareren <span class="aks" data-aks="."></span>. Angka ditulis dengan angka Bali yang diapit carik: 2026 → <span class="aks" data-aks="2026"></span>.</li>
      <li>Bawaannya ditulis <b>tanpa spasi</b> seperti di lontar, jadi konsonan akhir kata disambung gantungan ke kata berikutnya. Pilih <b>Berspasi</b> di atas kolom Tulis bila ingin kata-kata dipisah agar mudah dibaca.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dalam aksara Bali (Unicode). Agar gantungannya tampil benar di Word, pakai font aksara Bali seperti <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Balinese" target="_blank" rel="noopener">Noto Sans Balinese</a>. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya', 'Nomornya otomatis ditulis dengan angka Bali yang diapit carik, misalnya')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraBali;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan gantungan (sesudah adeg-adeg U+1B44) dari konsonannya, atau angka dari carik pembukanya
  const putus = t => t.replace(/(?<=[^\\s\\u1B44\\p{Nd}])(?=\\p{Lo})|(?<=[^\\s\\u1B44\\u1B5E\\p{Nd}])(?=\\p{Nd})/gu, '\\u200B');""")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Rahajeng rauh' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Paras paros sarpanaya, salunglung sabayantaka.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Bali. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 2026.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Balinese agar tampil benar.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraBali;")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Bali','Noto Sans Balinese'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('aksara Kawi', 'aksara Bali').replace('Aksara Kawi', 'Aksara Bali').replace('Alih aksara Kawi', 'Alih aksara Bali')
s = s.replace('/kawi/', '/bali/').replace('aksara-kawi', 'aksara-bali').replace('dokumen-kawi', 'dokumen-bali')
s = s.replace('kaw-Kawi', 'ban-Bali').replace('kaw-Latn', 'ban-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "ban"]')
s = s.replace('pasangan', 'gantungan')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))

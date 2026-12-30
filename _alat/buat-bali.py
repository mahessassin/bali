# Bangun ~/alih-aksara-bali/index.html dari halaman Jawa
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def bali(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(SALAM, JUDUL, SUKSMA, UNGKAPAN, WIANJANA, PANGANGGE, SWARA_A, GANTUNGAN, ANGKA_A, CARIK_A, SWALALITA,
 TANYA_A, GAMBAR_A) = bali(
    'Rahajeng rauh', 'Aksara Bali', 'Suksma', 'Sesonggan', 'Wianjana', 'Pangangge', 'Swara', 'Gantungan', 'Angka',
    'Pepaosan', 'Swalalita', 'Pitaken', 'Gambar')
CONTOH_GANTUNGAN, CONTOH_ADEG, CONTOH_DARMA, CONTOH_ANGKA = bali('astu', 'anak', 'dharma', 'tanggal 23')
KA = 'ᬩ'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Bali secara langsung, lengkap dengan gantungan, pangangge, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Bali · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Bali Online: Latin ke Aksara Bali dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Bali: Latin ⇄ aksara Bali dengan gantungan')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/bali')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/bali'")
s = s.replace('aksara-jawa.png', 'aksara-bali.png')
rep('content="#efe5d6" media', 'content="#efe8d4" media')
rep('content="#1e1712" media', 'content="#15161c" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Bali: tulisan {JUDUL} dan daun lontar"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSansBalinese-VF.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Bali dan sebaliknya, dengan gantungan, gempelan, pangangge (cecek, surang, bisah, ulu candra) dan uraian tiap suku kata, mendukung huruf Kawi dan Sanskerta (da madu, ba kembang, sa saga), ongkara, angka berapit carik, editor gambar untuk meletakkan aksara di atas foto, serta sesonggan dan ungkapan Bali. Tampilannya berwarna daun lontar dan nila, dengan ikatan lontar bertali kepeng yang bergoyang dan berkilau mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Bali';src:url('fonts/NotoSansBalinese-VF.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+1B00-1B7F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Bali','Noto Sans Balinese'")
s = s.replace('"Aksara Jawa"', '"Aksara Bali"')

# Palet daun lontar dan nila
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#efe8d4,#15161c);--g1:light-dark(#c9b783,#545a7e);--g2:light-dark(#d7c899,#434865);--g3:light-dark(#e2d7b3,#33364b);--g4:light-dark(#e9e2c8,#24263a);\n'
       ' --aksen:light-dark(#3d4e8e,#aab6ec);\n'
       ' --lempeng-garis:light-dark(#3b2f18,#dccb98);--lempeng-isi:light-dark(#f2e4b8,#2c2a22);--kilau:light-dark(#ffffff,#f4e8c6);--bulan:light-dark(#f4eedb,#1f2132);--aksen-ink:light-dark(#ffffff,#11131d);\n'
       ' --kayu:light-dark(#9a6b3d,#6e4b2c);--tali:light-dark(#b23a2a,#e07a62);\n'
       ' --bg:light-dark(#f9f6ec,#121319);--card:light-dark(#fffdf6,#1b1c24);--ink:light-dark(#2a2618,#eeeadb);\n'
       ' --soft:light-dark(#6e6750,#aca78f);--line:light-dark(#e7dfc6,#33354a);--hover:light-dark(#f3eedb,#252734);\n'
       ' --aks:light-dark(#2a2618,#f3efe2);')
for a, b in [('#3a2717', '#2a2618'), ('%233a2717', '%232a2618'), ('#8b5a2b', '#3d4e8e'), ('#e0b787', '#aab6ec'),
             ('#6e4520', '#3b2f18'), ('#f8f1e6', '#f6efdc')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "lontar: ['#f1e2b4', '#d6bd7a']")
rep("sogan: ['#5a3518', '#26140a']", "nila: ['#33407a', '#131830']")
s = s.replace("['#3d4e8e', 'soga']", "['#3d4e8e', 'nila']").replace("['#2a2618', 'cokelat sogan']", "['#2a2618', 'tinta lontar']")

# ---------------- Hero: ikatan lontar ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 720px}\n'
    '.lempeng-svg text{font-family:\'Aksara Bali\',\'Noto Sans Balinese\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di daun lontar (dibaca dengan daun dimiringkan ke kanan): nama Allah, nama pembuat, salam, tahun Saka
ATAS = bali("Allāh sub'hānahu wa ta'ālā", 'Mahésa Muhammad Élba', 'rahajeng rahayu', spasi=False)
BAWAH = bali('swasti śaka 1948', 'paras paros sarpanaya', 'salunglung sabayantaka', spasi=False)
def kolom(teks, x, y0):
    return f'<text transform="translate({x} {y0}) rotate(90)">{teks}</text>'
TULISAN = ''.join(kolom(t, 224 + k * 33, 96) for k, t in enumerate(ATAS)) + \
          ''.join(kolom(t, 224 + k * 33, 404) for k, t in enumerate(BAWAH))
LONTAR = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
      <!-- Sehelai daun lontar: panjang, ujung membulat, sedikit melengkung -->
      <path id="daun" d="M206,70 C206,58 214,52 226,52 L298,52 C310,52 318,58 318,70 C320,260 320,480 318,690 C318,702 310,708 298,708 L226,708 C214,708 206,702 206,690 C204,480 204,260 206,70 Z"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="360" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,170 C40,156 90,182 160,170 S280,156 340,170"/>
      <path d="M300,540 C360,526 410,554 470,540 S560,528 600,538"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Ikatan lontar: dua papan kayu (cakepan), beberapa helai daun, tali merah melewati lubang tengah dengan uang kepeng.
           Tulisan aksara Bali: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahésa Muhammad Élba", "rahajeng rahayu",
           "swasti śaka 1948" (2026 M), dan "paras paros sarpanaya" (saling menghargai). -->
      <g id="lempeng" role="presentation">
        <g transform="rotate(7 262 380)"><use href="#daun" transform="translate(-10 0) scale(1.08 1)" fill="var(--kayu)" opacity=".9"/></g>
        <g transform="rotate(4 262 380)"><use href="#daun" fill="var(--g2)" stroke="var(--lempeng-garis)" stroke-width="1.6" stroke-opacity=".5"/></g>
        <g transform="rotate(-3 262 380)"><use href="#daun" fill="var(--g3)" stroke="var(--lempeng-garis)" stroke-width="1.6" stroke-opacity=".5"/></g>
        <use href="#daun" fill="var(--lempeng-isi)"/>
        <use href="#daun" fill="url(#kilau)"/>
        <use href="#daun" fill="none" stroke="var(--lempeng-garis)" stroke-width="3" stroke-linejoin="round"/>
        <g fill="none" stroke="var(--lempeng-garis)" stroke-width="1.1" opacity=".22" stroke-linecap="round">
          <path d="M222,78 C222,280 222,480 222,684"/><path d="M302,78 C302,280 302,480 302,684"/>
        </g>
        <g font-size="19">{TULISAN}</g>
        <!-- Lubang tali di tengah daun -->
        <circle cx="262" cy="370" r="9" fill="var(--hero)" stroke="var(--lempeng-garis)" stroke-width="2"/>
        <path d="M262,370 C258,420 250,520 268,600 C282,660 318,700 344,722" fill="none" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
        <g transform="translate(352 736)">
          <circle r="24" fill="var(--kayu)" stroke="var(--lempeng-garis)" stroke-width="2.4"/>
          <circle r="17" fill="none" stroke="var(--lempeng-garis)" stroke-width="1.2" opacity=".6"/>
          <rect x="-6" y="-6" width="12" height="12" fill="var(--hero)" stroke="var(--lempeng-garis)" stroke-width="1.6"/>
        </g>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', LONTAR + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: lontar memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik lontar: kilau menyapu daun dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 4).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -80 + (1 - (1 - p) ** 3) * 640;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Bali';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../jawa/" title="Alih aksara Jawa">Aksara Jawa</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Bali</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#ungkapan">Ungkapan</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="ban-Bali">{SALAM}</span> Rahajeng rauh</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Bali</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#ungkapan">Ungkapan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../jawa/">Aksara Jawa</a>')
# Tautan ke Belajar aksara Bali (bagian JAWA-SAJA untuk Belajar Jawa sudah dibuang)
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, aksara Bali langsung muncul, lengkap dengan gantungan dan pangangge. Bisa juga sebaliknya, dari aksara ke Latin.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Aksara Bali").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Bali di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
HURUF_KHUSUS = [('é', 'taling'), ('^', 'aksara swara untuk vokal sesudahnya'), ('ā', 'tedung (a panjang)'), ('ī', 'ulu sari (i panjang)'), ('ū', 'suku ilut (u panjang)'),
                ('ṛ', 'ra repa'), ('ṝ', 'ra repa panjang'), ('ḷ', 'la lenga'), ('ḹ', 'la lenga panjang'), ('ö', 'pepet tedung (pepet panjang)'),
                ('ṭ', 'ta latik'), ('ḍ', 'da murda'), ('ṇ', 'na rambat'), ('ś', 'sa saga'), ('ṣ', 'sa sapa'),
                ('ṁ', 'cecek'), ('ḥ', 'bisah')]
papan = ''.join(f'<button type="button" data-h="{h}" title="{t}" aria-label="{h}, {t}">{h}</button>' for h, t in HURUF_KHUSUS)
potong('<span class="lbl-alat"><button type="button" id="tik-e-hp"', '<button type="button" id="hapus-hp"',
       '<span class="lbl-alat"><button type="button" id="hapus-hp"')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    f'''<textarea id="latin" spellcheck="false" autocomplete="off">Rahajeng rauh ring Bali.
Paras paros sarpanaya, salunglung sabayantaka.</textarea>
      <div class="papan hanya-maju" id="papan" role="group" aria-label="Sisipkan huruf berdiakritik">{papan}</div>''')
potong('        <button type="button" id="tik-e" class="hanya-maju">Sisipkan é</button>', '<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>',
       '<button type="button" id="pb-acak" class="hanya-maju">Ungkapan acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Bali di sini. Aksara swara dan huruf Kawi (da madu, sa saga, dan lainnya) juga dibaca.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       '<p class="cat hanya-maju"><b>e</b> = pepet, <b>é</b> = taling (ketik .e atau è juga bisa), <b>o</b> = taling tedung. Vokal di awal kata ditulis dengan ha; '
       'untuk aksara swara beri <b>^</b> di depannya: <b>^Indonésia</b> → <span class="aks">ᬇᬦ᭄ᬤᭀᬦᬾᬲᬶᬬ</span>. Untuk taling detya (ai/au, kata Kawi), beri <b>^</b> di antaranya: <b>da^itya</b> → <span class="aks">ᬤᬿᬢ᭄ᬬ</span>. '
       '<b>dh bh th kh gh ph</b> menjadi da madu, ba kembang, ta tawa, dan seterusnya: <b>dharma</b> → <span class="aks">ᬥᬃᬫ</span>. '
       'Huruf ā ī ū ṛ ś ṣ ṭ ḍ ṇ ada di tombol atas, atau ketik <b>.s .t .d .n .r</b>, <b>sh</b> → ś. <b>Om</b> menjadi ongkara <span class="aks">ᬒᬁ</span>. '
       'Koma dan titik menjadi carik <span class="aks">᭞</span> dan carik pareren <span class="aks">᭟</span>; angka diapit carik.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Bali</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', '<div id="hasil" class="aks" lang="ban-Bali" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Bali di aplikasi lain?</b> Pasang font aksara Bali, misalnya Noto Sans Balinese, agar gantungannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Balinese">Font Noto</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung gantungan"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi adeg-adeg"')

# CSS papan huruf
rep('.e-cepat{display:none}',
    '.e-cepat{display:none}\n'
    '.papan{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}\n'
    '.papan button{min-width:40px;min-height:36px;padding:0 10px;font:400 20px/1 var(--serif);color:var(--aksen);background:var(--hover);border-color:var(--line)}\n'
    '.papan button:hover{border-color:var(--aksen)}')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n  .papan{order:2;margin:8px 0 0}.papan button{min-width:36px;min-height:38px;padding:0 8px}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;", "  const { alihAksara, analisis, balik, WIANJANA, AKSARA_SWARA } = window.AksaraBali;")
s = s.replace("'aksj-'", "'aksb-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Bali')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Bali';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Bali' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'ban-Bali' : 'ban';\n    latin.lang = a === 'maju' ? 'ban' : 'ban-Bali';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Om Swastyastu', 'Rahajeng semeng', 'Denpasar', 'Singaraja', 'Klungkung', 'suksma', 'dharma', 'Tri Hita Karana', 'Ubud'];")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA = { kh: 'ka mahaprana', gh: 'ga gora', ch: 'ca laca', jh: 'ja jera', 'ṭ': 'ta latik', 'ṭh': 'ta murda mahaprana', 'ḍ': 'da murda', 'ḍh': 'da murda mahaprana',
    'ṇ': 'na rambat', th: 'ta tawa', dh: 'da madu', ph: 'pa kapal', bh: 'ba kembang', 'ś': 'sa saga', 'ṣ': 'sa sapa' };
  const WREASTRA = ['h', 'n', 'c', 'r', 'k', 'd', 't', 's', 'w', 'l', 'm', 'g', 'b', 'ng', 'p', 'j', 'y', 'ny'];
  const SWALAL = ['kh', 'gh', 'ch', 'jh', 'ṭ', 'ṭh', 'ḍ', 'ḍh', 'ṇ', 'th', 'dh', 'ph', 'bh', 'ś', 'ṣ'];
  // Aksara swara: klik menyisipkan ^ agar ditulis sebagai swara, bukan ha
  $('g-swara').innerHTML = ['a', 'ā', 'i', 'ī', 'u', 'ū', 'ṛ', 'ṝ', 'ḷ', 'ḹ', 'é', 'o'].map(l => tile(AKSARA_SWARA[l], l, '', /[ṛṝḷḹ]/.test(l) ? l : '^' + l)).join('')
    + tile('ᬐ', 'ai', 'airsana', '^ai') + tile('ᬒ', 'au', 'okara tedung', '^au');
  $('g-wyanjana').innerHTML = WREASTRA.map(l => tile(WIANJANA[l], l + 'a')).join('');
  $('g-swalalita').innerHTML = SWALAL.map(l => tile(WIANJANA[l], l + 'a', NAMA[l])).join('')
    + [['f', 'pa + rerekan'], ['v', 'wa + rerekan'], ['z', 'ja + rerekan'], ['q', 'ka + rerekan']].map(([l, n]) => tile(WIANJANA[l], l + 'a', n)).join('');
  // Gantungan ditampilkan menempel pada lingkaran titik (◌) sebagai pengganti aksara di atasnya
  $('g-pasangan').innerHTML = [...WREASTRA, ...SWALAL].map(l => tile('◌᭄' + WIANJANA[l], l + 'a', l === 'r' ? 'guwung' : l === 'y' ? 'nania' : l === 'w' ? 'suku kembung' : '')).join('');
  const PANGANGGE = [['kā', 'tedung'], ['ki', 'ulu'], ['kī', 'ulu sari'], ['ku', 'suku'], ['kū', 'suku ilut'], ['ké', 'taling'], ['ko', 'taling tedung'], ['ke', 'pepet'],
    ['kṛ', 'guwung macelek'], ['kṝ', 'guwung macelek tedung'], ['kḷ', 'la lenga'], ['kḹ', 'la lenga tedung'], ['kö', 'pepet tedung'], ['kang', 'cecek'], ['kar', 'surang'], ['kah', 'bisah'], ['kam̐', 'ulu candra'], ['k', 'adeg-adeg']];
  $('g-sandhangan').innerHTML = PANGANGGE.map(([l, n]) => tile(alihAksara(l), l, n)).join('')
    // Taling detya (ai) dan taling detya matedung (au): ditulis dengan ^ di antara a dan i/u
    + tile('ᬓᬿ', 'kai', 'taling detya', 'ka^i') + tile('ᬓᭁ', 'kau', 'taling detya matedung', 'ka^u') + tile('ᬓᬀ', '', 'ulu ricem', 'ᬀ');
  $('g-angka').innerHTML = [...Array(10)].map((_, i) => tile(String.fromCharCode(0x1B50 + i), String(i))).join('');
  const PADA = [['᭞', ',', 'carik'], ['᭟', '.', 'carik pareren'], ['᭝', ':', 'carik pamungkah'], ['ᬒᬁ', 'om', 'ongkara'], ['᭚', '', 'panti'], ['᭛', '', 'pamada'], ['᭜', '', 'windu'],
    ['᭟᭜᭟', '', 'pasalinan'], ['᭠', '', 'pameneng'], ['᭽', '', 'panti lantang'], ['᭾', '', 'pamada lantang']];
  $('g-pada').innerHTML = PADA.map(([c, l, n]) => tile(c, l, n, l || c)).join('');
  // Notasi gamelan: nada, tanda instrumen (digabung di atas/bawah nada), dan pukulan kendang
  const G = AksaraBali.GAMELAN, gabung = c => /[\u1B6B-\u1B73]/.test(c);
  $('g-gamelan').innerHTML = Object.keys(G).map(c => tile((gabung(c) ? '᭡' : '') + c, '', G[c].replace(/ \(.*\)/, '') + (gabung(c) ? ' (pada dong)' : ''), c)).join('');
  // Glif yang terlalu lebar (pamada lantang, panti lantang) dikecilkan agar muat di kotaknya
  document.fonts.ready.then(() => document.querySelectorAll('#g-pada .tile .aks, #g-gamelan .tile .aks').forEach(a => {
    const w = a.parentElement.clientWidth - 12, l = a.getBoundingClientRect().width; if (l > w) a.style.fontSize = Math.floor(parseFloat(getComputedStyle(a).fontSize) * w / l) + 'px';
  }));
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
  // Papan huruf berdiakritik di bawah kotak Latin; tidak mengambil fokus agar keyboard HP tetap terbuka
  $('papan').addEventListener('pointerdown', e => { if (e.target.closest('button')) e.preventDefault(); });
  $('papan').addEventListener('click', e => { const b = e.target.closest('button[data-h]'); if (b) sisip(b.dataset.h); });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Bali agar gantungan tampil, atau pakai Buat gambar.' : 'Tersalin';")
potong("  $('tik-e').addEventListener('click', () => sisip('é'));", "  $('hapus-hp').addEventListener('click', () => $('hapus').click());",
       "  $('hapus-hp').addEventListener('click', () => $('hapus').click());")

# ---------------- Ungkapan (pengganti paribasan) ----------------
UNGKAPAN_DATA = [
    {'l': 'Paras paros sarpanaya, salunglung sabayantaka.', 'a': 'Saling menghargai pendapat; bersatu dalam suka dan duka.',
     's': 'Ungkapan Bali tentang kebersamaan'},
    {'l': 'Tri Hita Karana', 'a': 'Tiga penyebab kesejahteraan: hubungan yang selaras dengan Tuhan (parhyangan), dengan sesama manusia (pawongan), dan dengan alam (palemahan).',
     's': 'Falsafah hidup masyarakat Bali'},
    {'l': 'Tat twam asi', 'a': 'Engkau adalah aku. Apa yang kita rasakan juga dirasakan orang lain, jadi perlakukan orang lain seperti diri sendiri.',
     's': 'Ajaran susila, dari bahasa Sanskerta'},
    {'l': 'Désa kala patra', 'a': 'Menyesuaikan diri dengan tempat, waktu, dan keadaan.',
     's': 'Prinsip adat Bali'},
    {'l': 'Rwa bhinéda', 'a': 'Dua hal yang berbeda tetapi selalu berpasangan dan saling melengkapi: baik dan buruk, siang dan malam.',
     's': 'Falsafah keseimbangan Bali'},
    {'l': 'Bhinnéka tunggal ika tan hana dharma mangrwa.', 'a': 'Berbeda-beda, tetapi satu jua; tidak ada kebenaran yang mendua.',
     's': 'Kakawin Sutasoma, Mpu Tantular; naskahnya terjaga dalam lontar Bali'},
]
for k in UNGKAPAN_DATA:
    k['x'] = bali(k['l'], spasi=False)[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="ban-Bali">{html.escape(k['x'])}</p><p class="l" lang="ban">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(UNGKAPAN_DATA))
UNGKAPAN_HTML = f'''<section class="kt" id="ungkapan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{UNGKAPAN}</span> Kearifan Bali</p>
    <h2>Ungkapan Bali</h2>
    <p class="isi">Ungkapan dan falsafah yang akrab dalam kehidupan orang Bali, ditulis dalam aksara Bali. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', UNGKAPAN_HTML)

UNGKAPAN_CSS = '''
/* Ungkapan Bali */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:26px;line-height:2.3;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', UNGKAPAN_CSS + '\n/* Arah & uraian */')

UNGKAPAN_JS = '''<script>
{
  // Ungkapan Bali: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraBali;
  const $ = id => document.getElementById(id);
  const UNGKAPAN = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  // Ikuti pilihan spasi di alat alih aksara
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(UNGKAPAN[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = UNGKAPAN[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Ungkapan acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(UNGKAPAN[Math.floor(Math.random() * UNGKAPAN.length)]));
}
</script>''' % json.dumps([k['l'] for k in UNGKAPAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', UNGKAPAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan pangangge</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">8 pelajaran aksara Bali</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Wreastra <span class="aks" aria-hidden="true">{WIANJANA}</span><small>18 aksara dasar untuk bahasa Bali: ha na ca ra ka, da ta sa wa la, ma ga ba nga, pa ja ya nya</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Swalalita <span class="aks" aria-hidden="true">{SWALALITA}</span><small>aksara mahaprana dan murda untuk kata Kawi dan Sanskerta, serta aksara serapan dengan rerekan</small></h3>
  <div class="grid" id="g-swalalita"></div>
  <h3>Swara <span class="aks" aria-hidden="true">{SWARA_A}</span><small>vokal mandiri, terutama untuk kata Kawi dan Sanskerta; tulis ^ di depan vokal</small></h3>
  <div class="grid" id="g-swara"></div>
  <h3>Gantungan dan gempelan <span class="aks" aria-hidden="true">{GANTUNGAN}</span><small>konsonan kedua dalam gugus, muncul otomatis sesudah konsonan mati</small></h3>
  <div class="grid" id="g-pasangan"></div>
  <h3>Pangangge <span class="aks" aria-hidden="true">{PANGANGGE}</span><small>tanda vokal (pangangge suara) dan penutup suku kata (pangangge tengenan)</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>di tengah kalimat diapit carik: <span class="aks" lang="ban-Bali">{CONTOH_ANGKA}</span></small></h3>
  <div class="grid" id="g-angka"></div>
  <h3>Tanda baca <span class="aks" aria-hidden="true">{CARIK_A}</span><small>carik, ongkara, dan hiasan naskah lontar</small></h3>
  <div class="grid" id="g-pada"></div>
  <h3>Notasi gamelan <span class="aks" aria-hidden="true">᭦᭡᭢᭣᭤</span><small>titilaras: nada ding dong deng dung dang, tanda instrumen, dan pukulan kendang</small></h3>
  <div class="grid" id="g-gamelan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
FAQ = [
    ('Apa itu aksara Bali?',
     'Aksara Bali adalah sistem tulisan untuk bahasa Bali, juga dipakai menulis bahasa Kawi dan Sanskerta, terutama di naskah lontar. Aksara ini berkembang dari aksara Kawi, sekerabat dengan aksara Jawa. Hurufnya terdiri atas 18 aksara wreastra untuk bahasa Bali, aksara swalalita untuk kata Kawi dan Sanskerta, aksara swara (vokal), gantungan dan gempelan, pangangge, angka, dan tanda baca seperti carik. Sampai sekarang aksara Bali diajarkan di sekolah dan terpasang di papan nama jalan dan kantor di Bali. Aksara Bali masuk Unicode pada versi 5.0 tahun 2006.',
     'Aksara Bali adalah sistem tulisan untuk bahasa Bali, juga dipakai menulis bahasa Kawi dan Sanskerta, terutama di naskah lontar. Aksara ini berkembang dari aksara <a href="../kawi/">Kawi</a>, sekerabat dengan aksara <a href="../jawa/">Jawa</a>. Hurufnya terdiri atas 18 <a href="#huruf">aksara wreastra</a> untuk bahasa Bali, aksara swalalita untuk kata Kawi dan Sanskerta, aksara swara (vokal), gantungan dan gempelan, pangangge, angka, dan tanda baca seperti carik. Sampai sekarang aksara Bali diajarkan di sekolah dan terpasang di papan nama jalan dan kantor di Bali. Aksara Bali masuk Unicode pada versi 5.0 tahun 2006.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Bali?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Bali langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya dhar pada dharma = da madu + surang. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Bali langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>dhar</i> pada <i>dharma</i> <span class="aks" lang="ban-Bali">{CONTOH_DARMA}</span> = da madu + surang. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana menulis é, pepet, da madu, sa saga, dan aksara swara?',
     'Huruf e dibaca pepet, é dibaca taling (ketik .e atau è juga bisa), dan o ditulis dengan taling tedung. Gabungan dh, bh, th, kh, gh, ph, ch, jh menjadi aksara mahaprana: da madu, ba kembang, ta tawa, dan seterusnya. Huruf ā ī ū ṛ ṭ ḍ ṇ ś ṣ bisa diketik dengan tombol di bawah kotak Latin, atau dengan .t .d .n .s .r; sh menjadi ś (sa saga). Vokal di awal kata ditulis dengan ha; beri tanda ^ di depan vokal untuk menulisnya dengan aksara swara. Kata Om ditulis dengan ongkara.',
     'Huruf <b>e</b> dibaca pepet, <b>é</b> dibaca taling (ketik .e atau è juga bisa), dan <b>o</b> ditulis dengan taling tedung. Gabungan <b>dh, bh, th, kh, gh, ph, ch, jh</b> menjadi aksara mahaprana: da madu, ba kembang, ta tawa, dan seterusnya. Huruf ā ī ū ṛ ṭ ḍ ṇ ś ṣ bisa diketik dengan tombol di bawah kotak Latin, atau dengan <b>.t .d .n .s .r</b>; <b>sh</b> menjadi ś (sa saga). Vokal di awal kata ditulis dengan ha; beri tanda <b>^</b> di depan vokal untuk menulisnya dengan aksara swara. Kata <i>Om</i> ditulis dengan ongkara <span class="aks" lang="ban-Bali">ᬒᬁ</span>.'),
    ('Bagaimana menulis ai dan au dalam aksara Bali?',
     'Pangangge taling detya menulis bunyi ai, dan taling detya matedung menulis au. Keduanya terutama dipakai untuk kata Kawi dan Sanskerta, misalnya daitya dan Kaurawa. Kata sehari-hari seperti pantai dan kerbau biasanya ditulis dua vokal dengan ha. Di alat ini, ai dan au ditulis dua vokal; untuk pangangge, tulis tanda ^ di antaranya: da^itya, ka^urawa. Di awal kata, ^ai dan ^au menjadi aksara swara airsana dan okara tedung.',
     'Pangangge <b>taling detya</b> <span class="aks" lang="ban-Bali">ᬓᬿ</span> menulis bunyi <b>ai</b>, dan <b>taling detya matedung</b> <span class="aks" lang="ban-Bali">ᬓᭁ</span> menulis <b>au</b>. Keduanya terutama dipakai untuk kata Kawi dan Sanskerta, misalnya <i>daitya</i> dan <i>Kaurawa</i>. Kata sehari-hari seperti <i>pantai</i> dan <i>kerbau</i> biasanya ditulis dua vokal dengan ha: <span class="aks" lang="ban-Bali">ᬧᬦ᭄ᬢᬳᬶ</span>.</p>\n      '
     '<p>Di alat ini, ai dan au ditulis dua vokal. Untuk pangangge, tulis tanda <b>^</b> di antaranya: <b>da^itya</b> → <span class="aks" lang="ban-Bali">ᬤᬿᬢ᭄ᬬ</span>, <b>ka^urawa</b> → <span class="aks" lang="ban-Bali">ᬓᭁᬭᬯ</span>. Di awal kata, <b>^ai</b> dan <b>^au</b> menjadi aksara swara airsana <span class="aks" lang="ban-Bali">ᬐ</span> dan okara tedung <span class="aks" lang="ban-Bali">ᬒ</span>.'),
    ('Apa itu gantungan, adeg-adeg, cecek, surang, dan bisah?',
     'Setiap aksara Bali berbunyi vokal a. Konsonan mati di tengah kata disambung dengan gantungan, yaitu bentuk kecil konsonan berikutnya di bawahnya; beberapa huruf ditulis sebagai gempelan yang menempel di sampingnya. Konsonan mati di akhir kalimat ditandai adeg-adeg. Bunyi ng, r, dan h di akhir suku kata ditulis dengan cecek, surang, dan bisah. Angka di tengah kalimat diapit carik. Lontar ditulis tanpa spasi, sehingga konsonan akhir kata menyatu dengan kata berikutnya; alat ini juga menulis seperti itu. Pilih Berspasi bila ingin kata-kata dipisah agar mudah dibaca.',
     f'Setiap aksara Bali berbunyi vokal a. Konsonan mati di tengah kata disambung dengan <b>gantungan</b>, yaitu bentuk kecil konsonan berikutnya di bawahnya: <i>astu</i> <span class="aks" lang="ban-Bali">{CONTOH_GANTUNGAN}</span>; beberapa huruf ditulis sebagai gempelan yang menempel di sampingnya. Konsonan mati di akhir kalimat ditandai <b>adeg-adeg</b>: <i>anak</i> <span class="aks" lang="ban-Bali">{CONTOH_ADEG}</span>. Bunyi ng, r, dan h di akhir suku kata ditulis dengan <b>cecek</b>, <b>surang</b>, dan <b>bisah</b>: <i>dharma</i> <span class="aks" lang="ban-Bali">{CONTOH_DARMA}</span>. Angka di tengah kalimat diapit carik: <i>tanggal 23</i> <span class="aks" lang="ban-Bali">{CONTOH_ANGKA}</span>. Lontar ditulis tanpa spasi, sehingga konsonan akhir kata menyatu dengan kata berikutnya; alat ini juga menulis seperti itu. Pilih <b>Berspasi</b> bila ingin kata-kata dipisah agar mudah dibaca.'),
    ('Kenapa aksara Bali tampil kotak-kotak?',
     'Perangkatmu belum punya font aksara Bali. Pasang font Noto Sans Balinese. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar.',
     'Perangkatmu belum punya font aksara Bali. Pasang font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Balinese">Noto Sans Balinese</a>. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Apakah alih aksara Bali ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Bali ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, dan Kawi, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, dan <a href="../kawi/">Kawi</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Bali</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/bali/'; node['image'] = 'https://aksara.terus.in/bali/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/bali/#aplikasi'; node['name'] = 'Alih Aksara Bali'
        node['url'] = 'https://aksara.terus.in/bali/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/bali/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Bali', 'Alih aksara aksara Bali ke Latin', 'Gantungan, cecek, surang, bisah, dan adeg-adeg',
                               'Huruf Kawi dan Sanskerta (aksara swalalita)', 'Uraian tiap suku kata', 'Editor gambar aksara Bali', 'Ungkapan Bali']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/bali/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="ban-Bali">{SUKSMA}<small>Suksma</small></div>\n    <p class="nuhun">Terima kasih kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Bali di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Balinese">Noto Sans Balinese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Sans Balinese © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Bali%20lengkap%20dengan%20gantungannya')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fbali%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraBali')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraBali.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Rahajeng rauh', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Suksma',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Paras paros sarpanaya,\\nsalunglung sabayantaka.', jenis: 'dua', ukuran: 80, ukuranLatin: 30, y: .46 })")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ᬳᬦᬘᬭᬓᬤᬢᬲᬯᬮᬫᬕᬩᬗᬧᬚᬬᬜ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Bali di aksara.terus.in/bali';")
rep("document.fonts.load('400 100px \"Aksara Bali\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Bali\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Bali\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Bali\"', '{KA}'),")
# tombol swara di editor dihapus (tandaiSwara ikut terhapus bersama tombol alat); ^ tetap bisa diketik
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Bali').replace('alih aksara Jawa ini', 'alih aksara Bali ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/bali')
s = s.replace('aksara Jawa', 'aksara Bali').replace('Aksara Jawa', 'Aksara Bali')
# tautan antarsitus yang sengaja ke Jawa
s = s.replace('<a href="../jawa/" title="Alih aksara Bali">Aksara Bali</a>', '<a href="../jawa/" title="Alih aksara Jawa">Aksara Jawa</a>')
s = s.replace('<a class="ganti-basa" href="../jawa/">Aksara Bali</a>', '<a class="ganti-basa" href="../jawa/">Aksara Jawa</a>')
s = s.replace('aksara <a href="../jawa/">Bali</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', 'lang="ban-Bali"')
s = s.replace('pasangan', 'gantungan').replace('Pasangan', 'Gantungan').replace('pangkon', 'adeg-adeg').replace('sandhangan', 'pangangge').replace('bergantungan', 'berpasangan')
# nama font Sunda Pasangan jangan ikut terganti
s = s.replace('Sunda Gantungan', 'Sunda Pasangan').replace('sunda-gantungan', 'sunda-pasangan').replace('SundaGantungan', 'SundaPasangan')

# Pemenggalan baris di editor: jangan putus sesudah adeg-adeg (gantungan), di dalam angka, atau sesudah carik pembuka angka
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /[\\u1B44\\p{Nd}]/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', "&& !LEKAT.test(akhir) && !(akhir === '\\u1B5E' && /\\p{Nd}/u.test(g[0]))) kata.push(")

# Metrik Noto Sans Balinese: naik ~1,36 em, turun ~0,84 em
rep('#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:1.9;', '#hasil{min-height:240px;color:var(--aks);font-size:var(--ukuran,24px);line-height:2.3;')
rep('.pamit{font-size:clamp(40px,5vw,60px);color:var(--ink);line-height:1.9}', '.pamit{font-size:clamp(40px,5vw,60px);color:var(--ink);line-height:2.3}')
rep('h: L.ukuran * 1.85, garis: 1', 'h: L.ukuran * 2.2, garis: 1')
rep(': L.ukuran * 1.85) + pad * 1.4', ': L.ukuran * 2.2) + pad * 1.4')
rep('const by = y + b.s * .95;', 'const by = y + b.s * (b.latin ? .95 : 1.3);')
rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep('/* Paribasan */', '/* Kepala bagian ungkapan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
# Motif khas Bali untuk pola editor dan latar bagian Huruf
import motif, hias
s = motif.pasang(s, 'bali', '#2a2618')
s = hias.pasang(s, [('᭚', '᭚', 'panti'), ('᭛', '᭛', 'pamada'), ('᭜', '᭜', 'windu'), ('᭟᭜᭟', '᭟᭜᭟', 'pasalinan'), ('᭠', '᭠', 'pameneng'), ('᭽', '᭽', 'panti lantang'), ('᭾', '᭾', 'pamada lantang')], 'Aksara Bali', catatan=' Ketik <b>ö</b> untuk pepet tedung <span class="aks">ᭃ</span> dan <b>^ai</b>, <b>^au</b> untuk <span class="aks">ᬐ ᬒ</span>. Panti, pamada, windu, dan tanda hiasan lain ada di bawah Contoh.')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))

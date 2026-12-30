/*!
 * Alih aksara Bali: mesin alih aksara Latin ⇄ aksara Bali
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/bali
 */
// Alih aksara Latin ⇄ aksara Bali (Unicode blok Bali, U+1B00–U+1B7F).
// Ejaan Latin bahasa Bali: e = pepet, é = taling, o = taling tedung. Huruf Kawi dan Sanskerta ikut didukung:
//   ā ī ū (tedung, ulu sari, suku ilut) · dh bh th kh gh ch jh ph (da madu, ba kembang, ta tawa, …)
//   ṭ ḍ ṇ ś ṣ ṛ ḷ ṁ ḥ, atau ketikan mudah .t .d .n .s .r .l .m .h · sh → ś · ṅ ñ = ng ny
// Gugus konsonan ditulis dengan gantungan atau gempelan (adeg-adeg U+1B44 lalu konsonan, digambar font).
// Vokal di awal kata ditulis dengan ha (ᬳ); tanda ^ di depan vokal menjadi aksara swara (^Indonésia → ᬇᬦ᭄ᬤᭀᬦᬾᬲᬶᬬ).
// Om ditulis dengan ongkara (ᬒᬁ). Angka diapit carik: 2026 → ᭞᭒᭐᭒᭖᭞.
(function (root) {
  const ADEG = '᭄', REREKAN = '᬴';
  const CECEK = 'ᬂ', SURANG = 'ᬃ', BISAH = 'ᬄ', ULU_CANDRA = 'ᬁ';
  const CARIK = '᭞', PAREREN = '᭟', PAMUNGKAH = '᭝';
  const ONGKARA = 'ᬒᬁ';
  // Notasi gamelan (U+1B61–1B7C): dilewatkan apa adanya, diberi nama saat disorot
  const GAMELAN = { '᭡': 'dong', '᭢': 'deng', '᭣': 'dung', '᭤': 'dang', '᭥': 'dang surang', '᭦': 'ding', '᭧': 'daeng', '᭨': 'deung', '᭩': 'daing', '᭪': 'dang gede',
    '᭫': 'tegeh (oktaf tinggi)', '᭬': 'endep (oktaf rendah)', '᭭': 'kempul', '᭮': 'kempli', '᭯': 'jegogan', '᭰': 'kempul dan jegogan', '᭱': 'kempli dan jegogan', '᭲': 'bende', '᭳': 'gong',
    '᭴': 'dug (tangan kanan terbuka)', '᭵': 'dag (tangan kanan terbuka)', '᭶': 'tuk (tangan kanan tertutup)', '᭷': 'tak (tangan kanan tertutup)',
    '᭸': 'pang (tangan kiri terbuka)', '᭹': 'pung (tangan kiri terbuka)', '᭺': 'plak (tangan kiri tertutup)', '᭻': 'pluk (tangan kiri tertutup)', '᭼': 'ping (tangan kiri terbuka)' };
  const ANGKA = [...Array(10)].map((_, i) => String.fromCharCode(0x1B50 + i));

  // Aksara wianjana: wreastra (bahasa Bali) dan swalalita (Kawi, Sanskerta)
  const WIANJANA = {
    h: 'ᬳ', n: 'ᬦ', c: 'ᬘ', r: 'ᬭ', k: 'ᬓ', d: 'ᬤ', t: 'ᬢ', s: 'ᬲ', w: 'ᬯ', l: 'ᬮ',
    m: 'ᬫ', g: 'ᬕ', b: 'ᬩ', ng: 'ᬗ', p: 'ᬧ', j: 'ᬚ', y: 'ᬬ', ny: 'ᬜ',
    kh: 'ᬔ', gh: 'ᬖ', ch: 'ᬙ', jh: 'ᬛ', 'ṭ': 'ᬝ', 'ṭh': 'ᬞ', 'ḍ': 'ᬟ', 'ḍh': 'ᬠ', 'ṇ': 'ᬡ',
    th: 'ᬣ', dh: 'ᬥ', ph: 'ᬨ', bh: 'ᬪ', 'ś': 'ᬰ', 'ṣ': 'ᬱ',
    // aksara serapan dengan rerekan
    f: 'ᬧ' + REREKAN, v: 'ᬯ' + REREKAN, z: 'ᬚ' + REREKAN, q: 'ᬓ' + REREKAN
  };
  const NAMA_KONS = {
    kh: 'ka mahaprana', gh: 'ga gora', ch: 'ca laca', jh: 'ja jera', 'ṭ': 'ta latik', 'ṭh': 'ta murda mahaprana',
    'ḍ': 'da murda alpaprana', 'ḍh': 'da murda mahaprana', 'ṇ': 'na rambat', th: 'ta tawa', dh: 'da madu',
    ph: 'pa kapal', bh: 'ba kembang', 'ś': 'sa saga', 'ṣ': 'sa sapa',
    f: 'fa (pa + rerekan)', v: 'va (wa + rerekan)', z: 'za (ja + rerekan)', q: 'qa (ka + rerekan)'
  };
  const nama = x => NAMA_KONS[x] || `${x}a`;
  const NAMA_GANTUNGAN = { r: 'guwung (gantungan ra)', y: 'nania (gantungan ya)', w: 'suku kembung (gantungan wa)' };

  const VOKAL = {
    a: '', i: 'ᬶ', u: 'ᬸ', 'é': 'ᬾ', o: 'ᭀ', e: 'ᭂ',
    'ā': 'ᬵ', 'ī': 'ᬷ', 'ū': 'ᬹ', 'ṛ': 'ᬺ', 'ṝ': 'ᬻ', 'ḷ': 'ᬼ', 'ḹ': 'ᬽ', 'ö': 'ᭃ'
  };
  const NAMA_VOKAL = {
    i: 'ulu', u: 'suku', 'é': 'taling', o: 'taling tedung', e: 'pepet', 'ā': 'tedung', 'ī': 'ulu sari', 'ū': 'suku ilut',
    'ṛ': 'guwung macelek', 'ṝ': 'guwung macelek tedung', 'ḷ': 'gantungan la lenga', 'ḹ': 'gantungan la lenga tedung', 'ö': 'pepet tedung'
  };
  const AKSARA_SWARA = {
    a: 'ᬅ', 'ā': 'ᬆ', i: 'ᬇ', 'ī': 'ᬈ', u: 'ᬉ', 'ū': 'ᬊ', 'ṛ': 'ᬋ', 'ṝ': 'ᬌ', 'ḷ': 'ᬍ', 'ḹ': 'ᬎ', 'é': 'ᬏ', o: 'ᬑ', ai: 'ᬐ', au: 'ᬒ'
  };
  // Diftong ai/au (terutama kata Kawi dan Sanskerta) ditulis dengan taling detya dan taling detya matedung.
  // Bawaannya ai/au tetap dua vokal (pantai → ᬧᬦ᭄ᬢᬳᬶ); tulis ^ di antaranya untuk pangangge: da^itya → ᬤᬿᬢ᭄ᬬ.
  const DIFTONG = { i: 'ᬿ', u: 'ᭁ' }, NAMA_DIFTONG = { i: 'taling detya', u: 'taling detya matedung' };
  const SELALU_SWARA = new Set(['ṛ', 'ṝ', 'ḷ', 'ḹ']);   // ṛ dan ḷ tanpa konsonan selalu aksara swara
  const AKHIR = { ng: CECEK, r: SURANG, h: BISAH };
  const NAMA_AKHIR = { ng: 'cecek', r: 'surang', h: 'bisah' };

  const TOKEN = /\^|ॐ|\u0310|ng|ny|kh|gh|ch|jh|ṭh|ḍh|th|dh|ph|bh|[aiuéoeāīūṛṝḷḹö]|[bcdfghjklmnpqrstvwyzṭḍṇśṣ]|[ṁḥ]|[0-9]+|[\s\S]/g;
  const TITIK = { t: 'ṭ', d: 'ḍ', n: 'ṇ', s: 'ṣ', r: 'ṛ', l: 'ḷ', m: 'ṁ', h: 'ḥ' };

  function siapkan(teks) {
    return teks.normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')   // .e = é (taling), pintasan untuk keyboard tanpa é
      .replace(/(?<=^|[\s\p{L}'^])\.([tdnsrlmh])/gu, (m, b) => TITIK[b])
      .replace(/ṃ/g, 'ṁ').replace(/ṙ/g, 'ṛ').replace(/ṅ/g, 'ng').replace(/ñ/g, 'ny')
      .replace(/(?<![\p{L}\p{M}'^])o[mṁ](?![\p{L}\p{M}])/gu, 'ॐ')   // Om → ongkara
      .replace(/[mṁ]\u0310/g, '\u0310')                                   // m\u0310 → ulu candra
      .replace(/[èêē]/g, 'é').replace(/[ëĕə]/g, 'e').replace(/[ôō]/g, 'o')
      .replace(/sh/g, 'ś').replace(/x/g, 'ks');
  }

  // Ketikan mudah → huruf berdiakritik untuk ditampilkan (besar-kecil huruf dipertahankan); ^ dibuang
  function latinRapi(teks) {
    const besar = (m, r) => (m !== m.toLowerCase() ? r.toUpperCase() : r);
    return teks.normalize('NFC')
      .replace(/(?<=^|[\s\p{L}'^])\.([tdnsrlmhTDNSRLMH])/gu, (m, b) => besar(b, TITIK[b.toLowerCase()]))
      .replace(/(?<=^|[\s\p{L}'^])\.([eE])/gu, (m, b) => (b === 'E' ? 'É' : 'é'))
      .replace(/\^/g, '').replace(/n'y/gi, m => m.replace("'", ''))
      .replace(/[\u1B4E\u1B4F\u1B5A-\u1B60\u1B61-\u1B7C\u1B7D-\u1B7F]/g, '').replace(/ {2,}/g, ' ');   // tanda hiasan tidak punya bacaan Latin
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // spasi: false = tulisan tradisional tanpa spasi; konsonan akhir kata disambung gantungan ke kata berikutnya
  function analisisInti(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    // awal[i] = token ke-i membuka kata baru sesudah spasi yang dihapus
    const awal = [];
    if (!spasi) {
      const t2 = [];
      let tandai = false;
      for (const x of t) {
        if (x === ' ' || x === '\t' || x === '\u00A0' || x === '-') { if (t2.length) tandai = true; continue; }
        t2.push(x); awal.push(tandai); if (x !== '^') tandai = false;
      }
      t = t2;
    }
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false, putus = false, swara = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) tambah(ADEG, '', 'adeg-adeg'); mati = false; };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1], lanjutAwal = !!awal[i + 1];
      const lanjutVokal = lanjut in VOKAL && !lanjutAwal;

      if (x === '^' && cur && !mati && !awal[i] && t[i - 1] === 'a' && (lanjut === 'i' || lanjut === 'u') && !lanjutAwal) {
        if (cur.a === AKSARA_SWARA.a) { cur.a = AKSARA_SWARA['a' + lanjut]; cur.l += lanjut; cur.k = [`aksara swara a${lanjut}`]; }   // ^a^i → ᬐ
        else tambah(DIFTONG[lanjut], lanjut, `${NAMA_DIFTONG[lanjut]} (a${lanjut})`);                                          // da^itya → ᬤᬿᬢ᭄ᬬ
        i++; swara = false; sesudahVokal = true; putus = false;
        continue;
      }
      if (x === '^') { if (!mati) swara = true; continue; }
      const pakaiSwara = swara; swara = false;

      if (x === 'ॐ') {                                                // Om
        tutup();
        baru(ONGKARA, 'om', 'ongkara (om)');
        mati = false; sesudahVokal = false; putus = false;
        continue;
      }

      if (x === 'a' && pakaiSwara && !mati && (lanjut === 'i' || lanjut === 'u') && !lanjutAwal) {   // ^ai → ᬐ (airsana), ^au → ᬒ (aukara)
        baru(AKSARA_SWARA['a' + lanjut], 'a' + lanjut, `aksara swara a${lanjut}`); i++;
        mati = false; sesudahVokal = true; putus = false;
        continue;
      }
      if (x in VOKAL) {
        if (!mati && (pakaiSwara || SELALU_SWARA.has(x)) && x in AKSARA_SWARA) baru(AKSARA_SWARA[x], x, `aksara swara ${x}`);
        else if (mati && awal[i]) tambah(ADEG + 'ᬳ' + VOKAL[x], x,          // tanpa spasi: anak iku → …ᬓ᭄ᬳᬶ…
          'gantungan ha' + (x === 'a' ? '' : ` + ${NAMA_VOKAL[x]} (${x})`));
        else if (mati) tambah(VOKAL[x], x, x === 'a' ? '' : `${NAMA_VOKAL[x]} (${x})`);
        else if (!awal[i] && /^[iīuū]$/.test(t[i - 1] || '')) {             // vokal sesudah i/u disambung ya/wa: ia → ᬳᬶᬬ
          const g = /[iī]/.test(t[i - 1]) ? 'y' : 'w';
          baru(WIANJANA[g] + VOKAL[x], x, x === 'a' ? `${g}a` : `${g}a + ${NAMA_VOKAL[x]} (${x})`);
        }
        else baru('ᬳ' + VOKAL[x], x, x === 'a' ? 'ha' : `ha + ${NAMA_VOKAL[x]} (${x})`);   // anak → ᬳᬦᬓ᭄
        mati = false; sesudahVokal = true; putus = false;
        continue;
      }

      if (x === '\u0310' || x === 'ṁ' || x === 'ḥ' || x === 'ᬀ') {         // ulu candra, cecek, bisah, ulu ricem (disisipkan dari kartu)
        const [a, n] = x === '\u0310' ? [ULU_CANDRA, 'ulu candra (m\u0310)'] : x === 'ᬀ' ? ['ᬀ', 'ulu ricem (m\u0310)'] : x === 'ṁ' ? [CECEK, 'cecek (ṁ)'] : [BISAH, 'bisah (ḥ)'];
        const l = x === '\u0310' || x === 'ᬀ' ? 'm\u0310' : x;
        if (cur && !mati) tambah(a, l, n);
        else { tutup(); seg.push(cur = { a, l, k: [n] }); }
        sesudahVokal = false;
        continue;
      }

      if (x in WIANJANA) {
        if (mati) {
          tambah(ADEG + WIANJANA[x], x, x in NAMA_GANTUNGAN ? NAMA_GANTUNGAN[x] : `gantungan ${nama(x)}`);   // Bali → ᬩᬮᬶ, astu → ᬳᬲ᭄ᬢᬸ
        } else if (x in AKHIR && sesudahVokal && !lanjutVokal) {
          tambah(AKHIR[x], x, `${NAMA_AKHIR[x]} (${x})`);                   // bangsa, darma, sareng, wantah
          sesudahVokal = false; putus = false;
          continue;
        } else {
          baru(WIANJANA[x], x, nama(x));
        }
        mati = true; sesudahVokal = false; putus = false;
        continue;
      }

      // Bukan huruf: tutup konsonan yang masih mati.
      if (x === "'" && mati) { putus = true; continue; }                    // pemisah suku kata
      tutup();
      sesudahVokal = false; putus = false;
      if (/^[0-9]+$/.test(x)) seg.push({ a: CARIK + [...x].map(d => ANGKA[d]).join('') + CARIK, l: x, k: ['angka, diapit carik'] });
      else if (x === ',') seg.push({ a: CARIK, l: x, k: ['carik'] });
      else if (x === '.') seg.push({ a: PAREREN, l: x, k: ['carik pareren'] });
      else if (x === ':') seg.push({ a: PAMUNGKAH, l: x, k: ['carik pamungkah'] });
      else if (x in GAMELAN) seg.push({ a: x, l: '', k: ['notasi gamelan: ' + GAMELAN[x]] });
      else if (x !== "'") seg.push({ a: x, l: x, k: [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Bali → Latin
  const DASAR = {};
  for (const [l, a] of Object.entries(WIANJANA)) if (a.length === 1) DASAR[a] = l;
  const DARI_REREKAN = { 'ᬧ': 'f', 'ᬯ': 'v', 'ᬚ': 'z', 'ᬓ': 'q' };
  const SWARA = {};
  for (const [l, a] of Object.entries(AKSARA_SWARA)) SWARA[a] = l;
  SWARA['ᬐ'] = 'ai'; SWARA['ᬒ'] = 'au';
  const BALIK_VOKAL = { 'ᬶ': 'i', 'ᬷ': 'ī', 'ᬸ': 'u', 'ᬹ': 'ū', 'ᬾ': 'é', 'ᬿ': 'ai', 'ᭀ': 'o', 'ᭁ': 'au', 'ᭂ': 'e', 'ᭃ': 'ö',
    'ᬺ': 'ṛ', 'ᬻ': 'ṝ', 'ᬼ': 'ḷ', 'ᬽ': 'ḹ' };
  const BALIK_AKHIR = { [CECEK]: 'ng', [SURANG]: 'r', [BISAH]: 'h', [ULU_CANDRA]: 'm\u0310', 'ᬀ': 'm\u0310' };

  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => {
      if (!suku) return;
      // ha tanpa konsonan lain di awal kata: vokal saja (ᬳᬦᬓ᭄ → anak)
      const awal = suku.c === 'h' && (out === '' || /[\s\p{P}᭞᭟]$/u.test(out)) && suku.v;
      out += (awal ? '' : suku.c) + suku.v + suku.f; suku = null;
    };
    const cs = [...teks.normalize('NFC').replace(/ᬒᬁ/g, 'ॐ')];
    for (let i = 0; i < cs.length; i++) {
      const c = cs[i];
      if (c === 'ॐ') { tutup(); out += 'om'; }
      else if (c in DASAR) { tutup(); suku = { c: DASAR[c], v: 'a', f: '', b: c }; }
      else if (c === REREKAN && suku && DARI_REREKAN[suku.b]) suku.c = DARI_REREKAN[suku.b];
      else if (suku && c === 'ᬵ') suku.v = suku.v === 'é' ? 'o' : suku.v === 'ai' ? 'au' : suku.v === 'e' ? 'eu' : 'ā';
      else if (suku && c in BALIK_VOKAL) suku.v = BALIK_VOKAL[c];
      else if (suku && c === ADEG) suku.v = '';
      else if (c in BALIK_AKHIR) { if (suku) suku.f += BALIK_AKHIR[c]; else out += BALIK_AKHIR[c]; }
      else if (c in SWARA) { tutup(); suku = { c: '', v: SWARA[c], f: '', b: c }; }
      else if (ANGKA.includes(c)) { tutup(); out += ANGKA.indexOf(c); }
      else if (c === CARIK) { tutup(); out += '᭞'; }
      else if (c === PAREREN) { tutup(); out += '.'; }
      else if (c === PAMUNGKAH) { tutup(); out += ':'; }
      else if (c === '\u200C' || c === '\u200D' || c === REREKAN || /[᭎᭏᭚-᭜᭠᭽-᭿]/.test(c)) { tutup(); }
      else { tutup(); out += c; }
    }
    tutup();
    // Angka diapit carik: ᭞᭒᭐᭒᭖᭞ → 2026; carik lain menjadi koma
    out = out.replace(/᭞(\d+)᭞/g, '$1').replace(/᭞/g, ',');
    // Huruf besar di awal kalimat
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Bali',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/bali',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraBali = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, WIANJANA, VOKAL, AKSARA_SWARA, AKHIR, ADEG, ANGKA, ONGKARA, GAMELAN, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraBali;
})(typeof window !== 'undefined' ? window : globalThis);

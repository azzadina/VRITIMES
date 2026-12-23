LANG = 'id'
CC = 'ID'
TAGS = ['#RilisPers', '#UMKM', '#TipsPR', '#PressRelease', '#BrandAwareness']
def times(pillar):
    return {'linkedin': '08:30 WIB', 'instagram_facebook': '12:00 WIB' if pillar in ('EDU', 'PROMO') else '19:30 WIB'}

SRC_PRICE = 'vritimes.com/id/service/pricing'
HN = 'Harcup & O\'Neill, Journalism Studies (2017)'
CI26 = 'Cision, State of the Media 2026'

POSTS = [
# 1 ── W1Tue EDU carousel: nilai berita
dict(slot='W1Tue', day_offset=6, pillar='EDU', format='carousel', slug='nilai-berita-kenapa-editor-memilih',  # moved to Sun 10 Jan (5 Jan = Isra Mikraj + existing reel)

 title='Kenapa editor memilih cerita tertentu: 15 nilai berita yang sudah diuji', cta='Simpan dan cek cerita berikutnya', src=['HN'], tags=['#NilaiBerita', '#TipsPR'],
 slides=[
  dict(t='cover', tag='rilis pers 101', title='kenapa editor memilih *cerita lain*, bukan cerita kamu', sub='15 nilai berita, sudah diuji'),
  dict(t='point', n='711', title='berita, *dibaca satu per satu*', body='Peneliti jurnalisme Tony Harcup dan Deirdre O\'Neill menganalisis 711 berita di surat kabar nasional Inggris. Kesimpulannya: sebuah cerita umumnya harus memenuhi **satu, lebih baik lagi beberapa**, dari 15 nilai berita.', src=HN),
  dict(t='stat', big='#2', label='*kejutan* ada di urutan kedua', body='Kabar buruk di urutan pertama (442 berita), kejutan kedua (345). Kabar baik, jenis yang paling sering diumumkan perusahaan, hanya di urutan ke-9 (137).', src=HN),
  dict(t='list', title='6 nilai berita yang *bisa dipakai* bisnis', items=['**Eksklusivitas**: data atau akses yang tidak dimiliki pihak lain', '**Kejutan**: kontras atau hal yang tidak biasa', '**Besaran**: berapa banyak orang yang terdampak', '**Relevansi**: kenapa pembaca ini perlu peduli', '**Audio-visual**: foto atau grafik yang layak dimuat', '**Tindak lanjut**: kaitan dengan isu yang sedang diberitakan']),
  dict(t='compare', title='berita sama, *peluang beda*', left=dict(h='satu nilai (kabar baik)', items=['"Kedai kopi lokal buka cabang baru di Bandung"']), right=dict(h='tiga nilai', items=['"Cabang ke-6 kedai kopi Bandung rekrut 40 lulusan SMK, sisa makanan turun 30% dalam uji coba"'])),
  dict(t='point', title='kabar baik butuh *mesin kedua*', body='"Kami meluncurkan" adalah kabar baik, dan kabar baik saja ada di dekat dasar daftar. Pasangkan dengan angka (besaran), sudut lokal (relevansi), atau temuan yang tidak terduga (kejutan).'),
  dict(t='cta', title='sebelum kirim: cerita kamu kena *2 nilai* apa?', items=['Lingkari di draf rilis', 'Kalau cuma satu, tambahkan data atau sudut lokal', 'Buka rilis dengan nilai yang paling kuat'], sources=[HN]),
 ],
 cap=dict(
  hook='Kenapa editor memilih cerita lain, bukan cerita kamu? Peneliti mengujinya pada 711 berita. 📰',
  lines=['Harcup & O\'Neill (Journalism Studies) menemukan: cerita umumnya perlu memenuhi satu, lebih baik beberapa, dari 15 nilai berita.', '', 'Yang mengejutkan: kabar baik hanya di urutan ke-9. Kabar buruk pertama, kejutan kedua.', '', '6 nilai yang bisa dipakai bisnis:', '• Eksklusivitas (data milik sendiri)', '• Kejutan (kontras, tidak biasa)', '• Besaran (berapa banyak orang)', '• Relevansi (kenapa pembaca peduli)', '• Audio-visual (foto yang layak muat)', '• Tindak lanjut (kaitkan dengan isu yang sedang ramai)'],
  li_hook='Sebagian besar pengumuman perusahaan adalah "kabar baik". Dalam studi 711 berita, kabar baik ada di urutan ke-9 dari 10.\nItu menjelaskan banyak pitch yang tidak dibalas.',
  li_body=['Tony Harcup dan Deirdre O\'Neill (Journalism Studies, 2017) menganalisis 711 berita di surat kabar nasional Inggris. Kesimpulannya, sebuah cerita umumnya harus memenuhi satu, lebih baik beberapa, dari 15 nilai berita. Saat dicocokkan dengan daftar mereka sebelumnya, kabar buruk muncul paling sering (442 berita), kejutan kedua (345), kabar baik kesembilan (137).', 'Bagi bisnis di Indonesia, artinya bukan membuat drama. Artinya memberi kabar baik sebuah "mesin kedua":'],
  li_points=['Eksklusivitas: data orisinal atau akses pertama untuk satu media.', 'Kejutan: kontras atau hasil yang tidak diduga.', 'Besaran: jumlah orang, toko, atau pelanggan yang terdampak.', 'Relevansi: alasan jelas kenapa pembaca media itu perlu peduli.', 'Audio-visual dan tindak lanjut: foto yang layak dimuat, atau kaitan dengan isu yang sedang diberitakan.'],
  li_close='Ambil pengumuman Anda berikutnya dan lingkari nilai berita yang dipenuhi. Kalau hanya satu, drafnya belum siap.',
  fb='Kenapa editor memilih cerita tertentu dan melewatkan yang lain? Peneliti menguji 15 "nilai berita" pada 711 berita. Begini cara memakainya untuk pengumuman Anda berikutnya 👇')),

# 2 ── W1Thu FUN single: 64 juta UMKM
dict(slot='W1Thu', pillar='FUN', format='single', slug='64-juta-umkm-60-persen-pdb',
 title='Lebih dari 64 juta UMKM menyumbang lebih dari 60% PDB', cta='Tag pemilik UMKM yang ceritanya layak diliput', src=['ID1'], tags=['#UMKM', '#FunFact'],
 slides=[dict(t='single_stat', tag='fun fact umkm', pre='indonesia punya lebih dari', big='64 juta', bsize=210, label='UMKM, penyumbang *>60% PDB*', body='Puluhan juta cerita usaha. Hanya sedikit yang pernah ditulis dalam format yang bisa dipakai redaksi.', sub='punya kabar? tulis rilisnya', src='Kemenko Perekonomian (2025)')],
 cap=dict(
  hook='Indonesia punya lebih dari 64 juta UMKM yang menyumbang lebih dari 60% PDB. Berapa yang pernah masuk berita? 🤔',
  lines=['Data Kemenko Perekonomian (2025):', '• Lebih dari 64 juta unit UMKM', '• Kontribusi lebih dari 60% PDB', '', 'Cabang baru, ekspor pertama, 30 karyawan baru di kota kecil: itu semua bahan berita untuk media lokal dan bisnis.', 'Sayangnya, kebanyakan tidak pernah ditulis dalam format yang bisa langsung dipakai redaksi.'],
  li_hook='Lebih dari 64 juta UMKM menyumbang lebih dari 60% PDB Indonesia (Kemenko Perekonomian, 2025).\nPorsi mereka di halaman berita bisnis jauh lebih kecil.',
  li_body=['Angka ini biasanya dibaca sebagai indikator ekonomi. Kami membacanya sebagai celah komunikasi: puluhan juta usaha punya cerita, tapi jarang dikemas dalam format yang bisa dipakai jurnalis.', 'Cerita yang biasanya dimuat media lokal dan bisnis bila dikemas dengan baik:'],
  li_points=['Rekrutmen: lowongan baru di sebuah kota, lengkap dengan jumlah dan sudut manusianya.', 'Ekspansi: cabang atau pabrik baru, dengan nilai investasi dan kapasitas.', 'Ekspor: pengiriman pertama ke pasar baru, dengan volume dan tujuan.', 'Dampak: petani, pemasok, atau warga sekitar yang terlibat, dengan angka.'],
  li_close='Kalau Anda pemilik UMKM, mana dari empat ini yang terjadi di usaha Anda tahun lalu?',
  fb='Fun fact: lebih dari 64 juta UMKM menyumbang lebih dari 60% PDB Indonesia. Kalau usaha Anda salah satunya, cerita Anda juga layak diliput 💙')),

# 3 ── W1Sat VIRAL single: 86%
dict(slot='W1Sat', pillar='VIRAL', format='single', slug='unpopular-opinion-jangan-blast-500-email',
 title='Unpopular opinion: blast rilis ke 500 email bukan strategi', cta='Kirim ke orang yang pegang daftar media', src=['CI26'], tags=['#PRlife', '#MediaRelations'],
 slides=[dict(t='single_stat', tag='unpopular opinion', pre='blast rilis ke 500 email itu *bukan strategi*.', tsize=62, big='86%',
   label='jurnalis menolak pitch yang *tidak relevan*', body='Kirim ke 20 jurnalis yang meliput topikmu, bukan 500 yang tidak.', sub='resolusi 2027: kirim lebih sedikit, lebih tepat', src=CI26)],
 cap=dict(
  hook='Unpopular opinion: blast rilis pers ke 500 email itu bukan strategi. 🙃',
  lines=['86% jurnalis bilang akan menolak pitch yang tidak relevan dengan pembaca atau desk mereka (Cision, State of the Media 2026).', '79% lebih mungkin merespons kalau pitch-nya relevan.', '', 'Daftar pendek yang pas lebih baik daripada daftar panjang yang meleset.', '', 'Setuju atau tidak? 👇'],
  ig_cta='Kirim ke orang yang pegang daftar media di tim kamu. Link di bio.',
  li_hook='86% jurnalis mengatakan akan menolak pitch yang tidak relevan dengan pembaca atau desk mereka.\nLalu kenapa daftar media banyak tim terus bertambah panjang?',
  li_body=['Angka ini berasal dari Cision State of the Media 2026 (lebih dari 1.800 jurnalis di seluruh dunia). Sisi baiknya: 79% lebih mungkin merespons pitch yang relevan dengan mereka.', 'Daftar panjang terasa aman karena terlihat seperti kerja keras. Kenyataannya, itu melatih jurnalis untuk mengabaikan nama Anda. Kebiasaan yang lebih baik untuk 2027:'],
  li_points=['Mulai dari ceritanya, lalu cari 20 jurnalis yang meliput topik itu.', 'Baca tiga tulisan terakhir mereka sebelum menulis pitch.', 'Jelaskan di kalimat pertama kenapa cerita ini cocok untuk pembacanya.', 'Gunakan distribusi luas untuk jangkauan dan arsip, dan pitch personal untuk jurnalis yang paling penting.'],
  li_close='Tim Anda di posisi mana: daftar panjang atau daftar pendek?',
  fb='Hot take untuk tim PR & marketing: daftar media yang lebih panjang bukan berarti lebih baik. 86% jurnalis menolak pitch yang tidak relevan 👇')),

# 4 ── W2Tue EDU carousel: PESO
dict(slot='W2Tue', pillar='EDU', format='carousel', slug='model-peso-posisi-rilis-pers',
 title='Model PESO: di mana posisi rilis pers', cta='Simpan untuk rencana kampanye berikutnya', src=['PESO'], tags=['#ModelPESO', '#StrategiMarketing'],
 slides=[
  dict(t='cover', tag='strategi pr', title='di mana posisi rilis pers dalam *model PESO*?', sub='paid · earned · shared · owned'),
  dict(t='list', title='*4 jenis* media', intro='Model PESO dari Gini Dietrich (diluncurkan 2014):', items=['**Paid**: iklan, konten bersponsor, email marketing', '**Earned**: publisitas dan hubungan media', '**Shared**: media sosial', '**Owned**: yang ada di website atau blog Anda sendiri'], src='Spin Sucks, PESO Model'),
  dict(t='point', n='3 dari 4', title='satu rilis menyentuh *tiga* jenis media', body='**Earned** saat dimuat media. **Owned** saat tayang di halaman newsroom Anda. **Shared** saat dibagikan tim dan mitra. Paid opsional: dorong yang sudah terbukti bagus.'),
  dict(t='compare', title='sekali kirim vs *terintegrasi*', left=dict(h='sekali kirim', items=['Rilis terkirim', 'Tidak ada yang membagikan', 'Tidak ada halaman di website', 'Hasil: "dapat beberapa link"']), right=dict(h='terintegrasi', items=['Rilis + halaman newsroom', 'Founder posting di LinkedIn', 'Pitch ke 3 jurnalis yang relevan', 'Boost post yang performanya terbaik'])),
  dict(t='list', title='rencana PESO *4 minggu* untuk satu pengumuman', items=['Minggu 1 **owned**: halaman newsroom, FAQ, visual', 'Minggu 2 **earned**: rilis + pitch yang disesuaikan', 'Minggu 3 **shared**: liputan dibagikan tim & mitra', 'Minggu 4 **paid**: boost kecil untuk konten terbaik']),
  dict(t='point', title='contoh', body='Brand fesyen muslim dari Bandung mengumumkan koleksi dari kain sisa produksi: **owned** halaman newsroom dengan foto proses, **earned** rilis + pitch ke desk gaya hidup & bisnis, **shared** founder dan reseller membagikan liputan, **paid** boost liputan terbaik di Instagram.'),
  dict(t='cta', title='rencanakan rilis *bersama* tiga lainnya', items=['Petakan tiap aset ke P, E, S, atau O', 'Beri setiap pengumuman halaman owned', 'Boost hanya yang sudah terbukti di earned media'], sources=['Spin Sucks, PESO Model']),
 ],
 cap=dict(
  hook='Rilis pers ada di mana dalam model PESO? Jawabannya: di tiga dari empat. 🧩',
  lines=['PESO = Paid, Earned, Shared, Owned (Gini Dietrich, 2014).', '', 'Satu rilis bisa jadi:', '• Earned (dimuat media)', '• Owned (halaman newsroom kamu)', '• Shared (dibagikan tim & mitra)', '', 'Paid belakangan: dorong yang sudah terbukti.', '', 'Geser untuk rencana 4 minggu satu pengumuman.'],
  li_hook='Rilis pers bukan "urusan PR saja". Dalam model PESO, satu rilis menyentuh tiga dari empat jenis media.\nKebanyakan tim hanya memakai satu.',
  li_body=['Model PESO dari Gini Dietrich (diluncurkan 2014 lewat buku Spin Sucks) membagi komunikasi menjadi paid, earned, shared, dan owned media. Satu pengumuman bisa bekerja di hampir semuanya, asal direncanakan sejak awal.', 'Struktur 4 minggu yang sederhana:'],
  li_points=['Minggu 1, owned: halaman newsroom berisi rilis, FAQ, dan visual yang bisa diunduh.', 'Minggu 2, earned: distribusikan rilis dan kirim pitch yang disesuaikan ke daftar jurnalis yang relevan.', 'Minggu 3, shared: founder dan tim membagikan liputan, mitra ikut membagikan ulang.', 'Minggu 4, paid: alokasikan anggaran kecil untuk konten yang performa organiknya paling baik.'],
  li_close='Huruf mana yang paling sering dilewatkan tim Anda?',
  fb='Paid, Earned, Shared, Owned: satu rilis pers bisa bekerja di tiga di antaranya. Ini rencana 4 minggu yang sederhana 👇')),

# 5 ── W2Thu EDU carousel: piramida terbalik
dict(slot='W2Thu', pillar='EDU', format='carousel', slug='piramida-terbalik-tulis-ulang-lead',
 title='Tulis ulang lead dengan piramida terbalik', cta='Simpan untuk draf berikutnya', src=['NNG'], tags=['#RilisPers', '#TipsMenulis'],
 slides=[
  dict(t='cover', tag='klinik menulis', title='tulis ulang lead dengan *piramida terbalik*', sub='ada contoh sebelum & sesudah'),
  dict(t='point', title='yang terpenting *di atas*', body='Piramida terbalik menaruh fakta kunci (siapa, apa, kapan, di mana, kenapa) di awal, detail di bawah. Nielsen Norman Group menemukan gaya ini meningkatkan pemahaman dan cocok untuk pembaca yang memindai.', src='Nielsen Norman Group (2018)'),
  dict(t='point', title='sebelum', exlab='sebelum', body='Terdengar familier?', ex='"PT ABC, perusahaan inovatif terdepan di bidang kemasan ramah lingkungan, dengan bangga mengumumkan bahwa setelah melalui riset berbulan-bulan, perusahaan resmi memulai operasional fasilitas barunya…"'),
  dict(t='point', title='sesudah', exlab='sesudah', body='Fakta sama, urutan beda. Editor bisa berhenti di kalimat pertama dan tetap dapat beritanya.', ex='"Produsen kemasan di Cikarang membuka pabrik senilai Rp25 miliar pada 4 Januari yang akan mengolah 3.000 ton botol minyak goreng bekas per tahun menjadi wadah makanan."'),
  dict(t='list', title='*urutan* yang bekerja', items=['Lead: 5W1H dalam satu-dua kalimat', 'Angka yang membuktikan pentingnya', 'Satu kutipan yang punya sudut pandang', 'Latar belakang dan konteks', 'Boilerplate dan kontak media']),
  dict(t='point', title='tes *potong dari bawah*', body='Hapus dua paragraf terakhir. Apakah beritanya masih ada? Kalau inti cerita ternyata tersembunyi di akhir, pindahkan ke atas.'),
  dict(t='cta', title='tiga pertanyaan untuk *setiap lead*', items=['Bisakah pembaca berhenti di sini dan tahu beritanya?', 'Ada angka di dua kalimat pertama?', 'Yang bekerja nama perusahaan, atau beritanya?'], sources=['Nielsen Norman Group (2018)']),
 ],
 cap=dict(
  hook='Lead rilis pers kamu, sebelum dan sesudah piramida terbalik. Fakta sama, hasil beda. ✍️',
  lines=['Piramida terbalik = informasi terpenting di awal, detail menyusul.', 'Nielsen Norman Group: gaya ini meningkatkan pemahaman dan cocok untuk pembaca yang memindai.', '', 'Urutannya:', '1. Lead (5W1H)', '2. Angka yang membuktikan pentingnya', '3. Satu kutipan yang punya sudut pandang', '4. Latar belakang', '5. Boilerplate + kontak', '', 'Coba tes potong-dari-bawah di draf berikutnya.'],
  li_hook='Banyak lead rilis pers dibuka dengan nama perusahaan dan ditutup dengan beritanya.\nPembaca, dan editor, membacanya dari arah sebaliknya.',
  li_body=['Piramida terbalik menaruh informasi terpenting di awal. Riset Nielsen Norman Group (Amy Schade, 2018) mencatat gaya ini meningkatkan pemahaman, mengurangi usaha membaca, dan sesuai dengan cara orang membaca di layar.', 'Tiga cek yang kami pakai untuk setiap lead:'],
  li_points=['Bisakah pembaca berhenti setelah kalimat pertama dan tetap tahu beritanya?', 'Apakah ada angka konkret di dua kalimat pertama?', 'Apakah kalimat dibuka dengan apa yang berubah, bukan "PT X dengan bangga mengumumkan"?', 'Tes potong dari bawah: hapus dua paragraf terakhir. Kalau beritanya hilang, berarti letaknya salah.'],
  li_close='Contoh sebelum/sesudah ada di PDF di atas. Versi mana yang akan dipilih editor Anda?',
  fb='Revisi kecil dengan dampak besar: taruh beritanya di depan. Contoh sebelum & sesudah ada di dalam 👇')),

# 6 ── W2Sat FUN carousel: jurnalis 2026
dict(slot='W2Sat', pillar='FUN', format='carousel', slug='jurnalis-2026-dalam-6-angka',
 title='Jurnalis di 2026 dalam 6 angka', cta='Bagikan ke tim komunikasi', src=['CI26'], tags=['#Jurnalisme', '#FunFact'],
 slides=[
  dict(t='cover', tag='fun fact', title='jurnalis di 2026, *dalam 6 angka*', sub='survei 1.800+ jurnalis', icons=['news', 'chart', 'mega'], art='frames'),
  dict(t='stat', big='50%', label='menyebut *misinformasi* tantangan terbesar', body='Buat rilis yang mudah diverifikasi: juru bicara bernama, data bersumber, kontak yang aktif.', src=CI26),
  dict(t='stat', big='49%', label='terkendala *sumber daya*', body='Tim makin kecil, beban makin besar. Naskah yang siap pakai yang menang.', src=CI26),
  dict(t='stat', big='62%', label='pakai *LinkedIn* untuk kerja, platform teratas', body='Halaman perusahaan dan profil founder Anda kini bagian dari ruang pers.', src=CI26),
  dict(t='stat', big='53%', label='menolak praktisi PR *memakai AI*', body='Hanya 21% yang setuju. Kekhawatiran mereka: spam, tulisan berkualitas rendah, tidak personal.', src=CI26),
  dict(t='stat', big='84%', label='terbuka untuk *email perkenalan*', body='Bahkan tanpa cerita untuk di-pitch. Kenalkan diri sebelum Anda butuh.', src=CI26),
  dict(t='cta', title='artinya untuk *rilis kamu berikutnya*', items=['Pastikan setiap fakta bisa dicek', 'Tulis naskah yang bisa langsung dimuat', 'Pakai AI untuk draf, bukan untuk fakta atau kutipan'], sources=[CI26]),
 ],
 cap=dict(
  hook='Jurnalis di 2026 dalam 6 angka. Angka ke-5 bisa mengubah cara tim kamu pakai AI. 🤖',
  lines=['Dari Cision State of the Media 2026 (1.800+ jurnalis):', '', '50% → misinformasi tantangan terbesar', '49% → terkendala sumber daya', '62% → LinkedIn platform kerja teratas', '53% → menolak praktisi PR pakai AI (21% setuju)', '84% → terbuka untuk email perkenalan, bahkan tanpa cerita', '', 'Artinya: fakta yang bisa dicek, naskah siap muat, pitch yang manusiawi.'],
  li_hook='53% jurnalis menolak praktisi PR memakai AI. Hanya 21% yang setuju.\nItu salah satu dari enam angka laporan Cision 2026 yang layak dibagikan ke tim Anda.',
  li_body=['Cision menyurvei lebih dari 1.800 jurnalis untuk State of the Media 2026. Beberapa temuan penting bagi siapa pun yang mengirim berita ke redaksi:'],
  li_points=['50% menyebut misinformasi sebagai tantangan terbesar, sedikit di atas keterbatasan sumber daya (49%).', '62% memakai LinkedIn untuk pekerjaan, platform teratas, di atas Instagram (54%) dan Facebook (53%).', 'Soal AI, yang dikhawatirkan adalah spam, tulisan berkualitas rendah, dan kurangnya personalisasi, bukan alatnya.', '84% mengatakan cara terbaik memulai hubungan adalah email perkenalan sederhana, bahkan tanpa cerita.'],
  li_close='Pegangan kami: pakai AI untuk draf, jangan untuk mengarang fakta atau kutipan, dan pastikan setiap angka di rilis mudah dicek. Angka mana yang paling mengejutkan Anda?',
  fb='Apa yang dihadapi jurnalis di 2026? Enam angka dari survei terhadap 1.800+ jurnalis 👇')),

# 7 ── W3Mon EDU carousel: press kit
dict(slot='W3Mon', pillar='EDU', format='carousel', slug='checklist-press-kit-yang-dibuka-editor',
 title='Checklist press kit yang benar-benar dibuka editor', cta='Simpan sebagai checklist press kit', src=['CI26'], tags=['#PressKit', '#TipsPR'],
 slides=[
  dict(t='cover', tag='checklist pr', title='checklist press kit yang *benar-benar dibuka* editor', sub='satu link, bukan sembilan lampiran'),
  dict(t='stat', big='47%', label='ingin *data yang kuat* dalam pitch ideal', body='Taruh angka Anda di fact sheet, lengkap dengan sumber di sebelah setiap angka.', src=CI26),
  dict(t='stat', big='45%', label='ingin *embargo atau akses lebih awal*', body='Kalau ceritanya bisa menunggu, beri waktu ke jurnalis kunci. Tulis tanggal, jam, dan zona waktu embargo.', src=CI26),
  dict(t='list', title='yang *wajib* ada', items=['Rilis dalam bentuk teks (plus link halaman live)', '3–5 foto resolusi tinggi dengan caption & kredit', 'File logo: warna + putih, PNG/SVG', 'Fact sheet: angka, tanggal, sumber', 'Bio + foto juru bicara', 'Kontak yang hari itu bisa ditelepon']),
  dict(t='point', title='buat *lokal*', body='Di Indonesia, siapkan fact sheet dan caption foto dalam **Bahasa Indonesia** (tambahkan versi Inggris bila menyasar media bisnis berbahasa Inggris). Cantumkan zona waktu embargo: **WIB**.'),
  dict(t='compare', title='yang *dibuka*', left=dict(h='diabaikan', items=['9 lampiran, 40 MB', 'IMG_2031.jpg', 'Logo ditempel di file Word']), right=dict(h='dibuka', items=['Satu link folder', 'peluncuran_foto1_kredit.jpg', 'Logo PNG + SVG'])),
  dict(t='cta', title='buat sekali, *perbarui tiap peluncuran*', items=['Satu folder evergreen', 'Subfolder bertanggal per pengumuman', 'Cek semua link sebelum kirim'], sources=[CI26]),
 ],
 cap=dict(
  hook='Checklist press kit yang benar-benar dibuka editor (petunjuk: satu link, bukan sembilan lampiran). 📁',
  lines=['Survei Cision 2026 terhadap 1.800+ jurnalis:', '• 47% ingin data yang kuat dalam pitch ideal', '• 45% ingin embargo atau akses lebih awal', '', 'Isi press kit kamu:', '✓ Rilis dalam teks + link halaman live', '✓ 3–5 foto beresolusi tinggi dengan caption', '✓ File logo (PNG + SVG)', '✓ Fact sheet lengkap dengan sumber', '✓ Bio + foto juru bicara', '✓ Kontak yang bisa dihubungi'],
  li_hook='47% jurnalis ingin data yang kuat dalam pitch. 45% ingin embargo atau akses lebih awal.\nPress kit yang baik memberikan keduanya sebelum diminta.',
  li_body=['Angka tersebut berasal dari Cision State of the Media 2026 (1.800+ jurnalis). Namun banyak press kit masih berupa tumpukan lampiran dengan nama file seperti IMG_2031.jpg.', 'Struktur yang kami sarankan:'],
  li_points=['Satu link folder, bukan lampiran: bagian evergreen plus subfolder bertanggal untuk tiap pengumuman.', 'Rilis dalam teks biasa dan link ke halaman live-nya.', '3–5 foto beresolusi tinggi dengan caption dan kredit, serta file logo PNG dan SVG.', 'Fact sheet yang setiap angkanya disertai sumber.', 'Bio dan foto juru bicara, serta kontak yang bisa dihubungi hari itu. Bila ada embargo, tulis tanggal, jam, dan WIB.'],
  li_close='Checklist lengkap ada di PDF di atas. Simpan untuk peluncuran berikutnya.',
  fb='Sebelum peluncuran berikutnya, cek press kit Anda dengan checklist ini. Disusun dari apa yang jurnalis bilang mereka butuhkan 👇')),

# 8 ── W3Wed VIRAL carousel: jargon
dict(slot='W3Wed', pillar='VIRAL', format='carousel', slug='kamus-jargon-pr',
 title='Kamus jargon PR: yang kamu tulis vs yang editor baca', cta='Tag rekan yang masih menulis "sinergi"', src=['CI'], tags=['#PRlife', '#Copywriting'],
 slides=[
  dict(t='cover', tag='yang editor sebenarnya baca', title='kamus *jargon PR*', sub='jangan tersinggung. oke, sedikit.'),
  dict(t='compare', title='kamu tulis / *editor baca*', left=dict(h='kamu tulis', items=['"terdepan di industrinya"', '"solusi inovatif"', '"dengan bangga mengumumkan"']), right=dict(h='editor baca', items=['"buktinya mana?"', '"jadi, fungsinya apa?"', '"lompat ke paragraf dua"'])),
  dict(t='compare', title='kamu tulis / *editor baca*', left=dict(h='kamu tulis', items=['"sinergi strategis"', '"game-changer"', '"berkomitmen penuh"']), right=dict(h='editor baca', items=['"dua logo, tanpa berita"', '"game yang mana?"', '"komitmen yang seperti apa?"'])),
  dict(t='stat', big='72%', label='jurnalis menyebut rilis *sumber paling berguna* dari PR', body='Berguna artinya bisa langsung dipakai. Jargon yang pertama dihapus.', src='Cision, State of the Media 2025'),
  dict(t='list', title='ganti kata sifat dengan *fakta*', items=['"terdepan" → "dipakai 1.200 klinik"', '"inovatif" → fungsinya dalam satu kalimat', '"game-changer" → sebelum vs sesudah, dalam angka', '"dengan bangga mengumumkan" → langsung umumkan']),
  dict(t='cta', title='kalau tidak bisa *dikutip*, hapus', items=['Cari semua kata sifat di draf', 'Ganti dengan angka atau contoh', 'Baca lead-nya keras-keras'], sources=['Cision, State of the Media 2025']),
 ],
 cap=dict(
  hook='Kamus jargon PR: yang kamu tulis vs yang sebenarnya dibaca editor. 😅',
  lines=['"terdepan di industrinya" → buktinya mana?', '"solusi inovatif" → fungsinya apa?', '"dengan bangga mengumumkan" → lompat ke paragraf dua', '"sinergi strategis" → dua logo, tanpa berita', '"game-changer" → game yang mana?', '', 'Ganti setiap kata sifat dengan fakta.', '', 'Yang mana pernah kamu tulis tahun ini? 👇'],
  ig_cta='Tag rekan yang masih menulis "sinergi". Link di bio.',
  li_hook='"Terdepan", "inovatif", "game-changer".\nSetiap kata ini membuat rilis lebih sulit dipakai jurnalis.',
  li_body=['72% jurnalis masih menyebut rilis pers sebagai sumber paling berguna dari tim PR (Cision, State of the Media 2025). Berguna berarti bisa dipakai: naskah yang bisa dikutip tanpa harus menebak maksudnya.', 'Satu kali sunting yang menghapus sebagian besar jargon:'],
  li_points=['Cari kata sifat dan superlatif di draf.', 'Ganti masing-masing dengan angka, jenis pelanggan, atau contoh konkret.', 'Ganti "dengan bangga mengumumkan" dengan pengumumannya langsung.', 'Baca lead keras-keras. Kalau terdengar seperti brosur, tulis ulang.'],
  li_close='Frasa apa yang ingin Anda larang di semua rilis 2027?',
  fb='Kami menerjemahkan jargon PR ke apa yang sebenarnya dibaca editor 😅 Tim Anda paling sering pakai yang mana?')),

# 9 ── W3Fri PROMO single: fitur
dict(slot='W3Fri', pillar='PROMO', format='single', slug='satu-rilis-tiga-lapis-jangkauan',
 title='Satu rilis, tiga lapis jangkauan', cta='Lihat paket lewat link', src=['SERVICE', 'PRICE'], tags=['#RilisPers', '#VRITIMES'],
 slides=[dict(t='promo', tag='cara kerja vritimes', title='satu rilis. *tiga* tempat ia bekerja untukmu.', tsize=92,
   items=['**Jaringan media**: penempatan terjamin per rilis (jumlah sesuai paket)', '**Halaman rilis** dengan backlink ke website kamu', '**Kanal sosial VRITIMES** + laporan pasca-distribusi'],
   price='paket & harga terbaru — cek link', src='vritimes.com/id/service', ribbon=True)],
 cap=dict(
  hook='Satu rilis pers, tiga tempat ia terus bekerja untuk bisnismu. 💙',
  lines=['Dengan VRITIMES, satu rilis tayang di:', '', '1️⃣ Jaringan media kami: penempatan terjamin per rilis (jumlah sesuai paket)', '2️⃣ Halaman rilis kamu, dengan backlink ke website', '3️⃣ Kanal sosial VRITIMES, plus laporan pasca-distribusi', '', 'Tulis, kirim, dan pantau dari satu dashboard.'],
  ig_cta='Cek paket dan harga terbaru di link bio.',
  li_hook='Rilis pers seharusnya tidak hilang sehari setelah terbit.\nIni tiga tempat satu rilis VRITIMES terus bekerja.',
  li_body=['VRITIMES adalah platform distribusi rilis pers untuk startup dan UMKM: buat, distribusikan, dan lihat laporannya dari satu dashboard. Setiap rilis bekerja di tiga lapis:'],
  li_points=['Earned: penempatan terjamin di jaringan media kami (jumlah sesuai paket).', 'Owned: halaman rilis dengan backlink ke website Anda.', 'Shared: rilis dibagikan di kanal sosial VRITIMES, lalu Anda menerima laporan pasca-distribusi untuk atasan atau klien.'],
  li_close='Detail paket dan harga terbaru ada di halaman harga. Kami tidak mencantumkan angka di post karena paket bisa berubah; link selalu menampilkan versi terbaru.',
  fb='Satu rilis pers, tiga lapis jangkauan: jaringan media, halaman rilis dengan backlink, dan kanal sosial VRITIMES. Lihat cara kerjanya 👇')),

# 10 ── W4Mon EDU carousel: template pengumuman
dict(slot='W4Mon', pillar='EDU', format='carousel', slug='template-rilis-pendanaan-kemitraan-peluncuran',
 title='Pendanaan, kemitraan, peluncuran: isi wajib tiap rilis', cta='Simpan ketiga templatenya', src=['CI26', 'HN'], tags=['#RilisPers', '#StartupIndonesia'],
 slides=[
  dict(t='cover', tag='template', title='3 pengumuman, *3 template*', sub='pendanaan · kemitraan · peluncuran'),
  dict(t='point', n='01', title='pendanaan', body='Nilai, tahap pendanaan, investor utama (jika diungkap), **untuk apa dananya, dalam angka**, dan kutipan soal "kenapa sekarang".', ex='"Startup agritech Yogyakarta raih Rp20 miliar untuk bawa cold storage ke 200 desa penghasil cabai"', exlab='judul'),
  dict(t='point', n='02', title='kemitraan', body='Siapa melakukan apa untuk siapa, **apa yang berubah bagi pelanggan**, di mana, mulai kapan. Satu kutipan dari tiap pihak, bukan dua ucapan terima kasih.', ex='"Jaringan apotek dan aplikasi logistik antar obat resep dalam 2 jam di 15 kota mulai Februari"', exlab='judul'),
  dict(t='point', n='03', title='peluncuran produk', body='Masalah → produk → **harga & ketersediaan** → bukti (hasil uji coba) → visual.', ex='"Brand sambal Medan luncurkan kemasan sachet Rp2.000 di 5.000 warung setelah uji coba 3 bulan"', exlab='judul'),
  dict(t='stat', big='47%', label='jurnalis ingin *data yang kuat* dalam pitch', body='45% ingin embargo atau akses lebih awal. Untuk pengumuman besar, tawarkan embargo ke media kunci.', src=CI26),
  dict(t='list', title='tambahkan *nilai berita kedua*', items=['**Besaran**: berapa pelanggan, outlet, lapangan kerja', '**Relevansi**: kenapa penting di sini', '**Kejutan**: hasil yang tidak diduga', '**Tindak lanjut**: kaitkan dengan tren yang sedang diberitakan'], src=HN),
  dict(t='cta', title='kerangka sama, *isi wajib beda*', items=['Pendanaan → penggunaan dana dalam angka', 'Kemitraan → apa yang berubah bagi pelanggan', 'Peluncuran → harga, tanggal, tempat beli'], sources=[CI26, HN]),
 ],
 cap=dict(
  hook='Pendanaan, kemitraan, atau peluncuran? Isi wajib tiap rilis berbeda. 3 template di dalam. 📋',
  lines=['01 Pendanaan: nilai, tahap, investor, penggunaan dana dalam angka, kenapa sekarang', '02 Kemitraan: siapa melakukan apa untuk siapa, apa yang berubah bagi pelanggan', '03 Peluncuran: masalah → produk → harga & ketersediaan → bukti → visual', '', '47% jurnalis ingin data yang kuat dalam pitch; 45% ingin embargo atau akses lebih awal (Cision, 2026).', '', 'Lalu tambahkan nilai berita kedua: besaran, relevansi, kejutan, atau tindak lanjut.'],
  li_hook='Rilis pendanaan, kemitraan, dan peluncuran produk terlihat mirip. Editor menilainya dari hal yang berbeda.\nTiga template, lengkap dengan isi wajibnya.',
  li_body=['Cision State of the Media 2026 menemukan 47% jurnalis ingin data yang kuat dalam pitch dan 45% ingin embargo atau akses lebih awal. Apa yang dihitung sebagai "data" bergantung pada jenis pengumumannya:'],
  li_points=['Pendanaan: nilai, tahap, investor utama jika diungkap, dan apa yang akan dilakukan dana itu dalam angka (rekrutmen, pasar baru, kapasitas). "Untuk mempercepat pertumbuhan" bukan penggunaan dana.', 'Kemitraan: siapa melakukan apa untuk siapa dan apa yang berubah bagi pelanggan, dengan tanggal dan wilayah. Satu kutipan bermakna dari tiap pihak.', 'Peluncuran: masalahnya, produknya, harga dan ketersediaan, bukti awal, dan visual.', 'Untuk ketiganya, tambahkan nilai berita kedua (Harcup & O\'Neill): besaran, relevansi, kejutan, atau tindak lanjut.'],
  li_close='Dari ketiganya, mana yang paling sering diumumkan tim Anda?',
  fb='Tiga jenis pengumuman, tiga template berbeda. Simpan sebelum rilis berikutnya 👇')),

# 11 ── W4Wed FUN single: boilerplate
dict(slot='W4Wed', pillar='FUN', format='single', slug='asal-usul-kata-boilerplate',
 title='Asal-usul kata "boilerplate"', cta='Bagikan ke yang menulis boilerplate di kantor', src=['MW'], tags=['#FunFact', '#SejarahPR'],
 slides=[dict(t='single_stat', tag='fun fact', pre='"boilerplate" di rilismu berasal dari *pelat ketel uap*', tsize=60, big='1893', bsize=250,
   label='pemakaian pertama di *dunia surat kabar*', body='Sindikat mengirim berita siap cetak ke koran kecil dalam bentuk pelat logam yang mirip pelat ketel uap. Kini: paragraf "Tentang Kami" yang disalin jurnalis apa adanya.', src='Merriam-Webster, "boilerplate"')],
 cap=dict(
  hook='Fun fact: "boilerplate" di akhir rilis pers ternyata dinamai dari pelat ketel uap. 🚂',
  lines=['Sebelum era komputer, sindikat berita mengirim artikel siap cetak ke koran-koran kecil (sering mingguan) dalam bentuk pelat logam.', 'Para pencetak menjulukinya "boiler plates" karena mirip pelat yang dipakai untuk membuat ketel uap.', 'Pemakaian pertama dalam arti ini: 1893 (Merriam-Webster).', '', 'Sekarang: 3 kalimat "Tentang Kami" yang disalin jurnalis kata per kata. Layak diperbarui tiap kuartal.'],
  li_hook='"Boilerplate" di akhir setiap rilis pers dinamai dari pelat ketel uap.\nSepotong sejarah kecil, sekaligus pengingat untuk memperbarui milik Anda.',
  li_body=['Menurut Merriam-Webster, arti "boilerplate" di dunia surat kabar tercatat sejak 1893: materi sindikasi yang dikirim ke koran (kebanyakan mingguan) dalam bentuk pelat. Para pencetak menamainya dari pelat yang dipakai untuk membuat ketel uap.', 'Lama-lama kata ini berarti teks standar yang dipakai berulang. Dalam rilis pers, inilah paragraf yang disalin jurnalis tanpa diedit, jadi justru layak mendapat perhatian lebih:'],
  li_points=['Siapa Anda dan apa yang Anda kerjakan, dalam satu kalimat.', 'Sejak kapan, di mana, dan seberapa besar (pelanggan, tim, wilayah) dengan angka yang bisa dipertanggungjawabkan.', 'Link resmi, tanpa kalimat promosi yang harus dipotong jurnalis.'],
  li_close='Kapan terakhir kali perusahaan Anda memperbarui boilerplate-nya?',
  fb='Fun fact untuk orang PR: "boilerplate" berasal dari pelat cetak abad ke-19 yang mirip pelat ketel uap 🚂')),

# 12 ── W4Fri PROMO single: jelang Imlek
dict(slot='W4Fri', pillar='PROMO', format='single', slug='umumkan-sebelum-libur-imlek',
 title='Umumkan sebelum libur Imlek', cta='Cek harga terbaru di link', src=['PRICE'], tags=['#RilisPers', '#VRITIMES'],
 slides=[dict(t='promo', tag='jelang imlek', title='umumkan *sebelum* libur Imlek',
   items=['**Cara manual**: susun daftar, cari email, tulis tiap pitch, kejar follow-up', '**VRITIMES**: tulis sekali → pilih paket → tayang → laporan', 'Penempatan media terjamin per rilis (jumlah sesuai paket)'],
   price='harga terbaru — cek link', src=SRC_PRICE, ribbon=True)],
 cap=dict(
  hook='Imlek jatuh pada 6 Februari. Pengumuman Q1 kamu sudah tayang sebelum libur? 🧧',
  lines=['Akhir Januari adalah rentang kerja penuh terakhir sebelum libur Imlek (Sabtu, 6 Februari).', 'Banyak tim, juga redaksi, bekerja lebih ringan saat libur. Kabar yang dikirim sekarang punya ruang untuk dimuat.', '', 'Cara manual: susun daftar, cari email, tulis tiap pitch, kejar follow-up.', 'Dengan VRITIMES: tulis sekali → pilih paket → tayang → laporan.', '', 'Paket & harga terbaru: link di bio.'],
  ig_cta='Cek paket dan harga terbaru di link bio.',
  li_hook='Tahun Baru Imlek jatuh pada Sabtu, 6 Februari.\nKalau Anda punya kabar untuk Q1, rentang kerja penuh terakhir sebelum libur adalah sekarang.',
  li_body=['Banyak tim dan redaksi bekerja lebih ringan saat libur, dan kotak masuk kembali penuh begitu semua kembali. Mengirim sebelum libur memberi cerita Anda ruang untuk dimuat.', 'Bandingkan dua jalurnya secara jujur:'],
  li_points=['Manual: menyusun dan memverifikasi daftar media, mencari email yang tepat, menulis dan menyesuaikan tiap pitch, follow-up, lalu memantau liputan sendiri.', 'VRITIMES: tulis rilis sekali, pilih paket, dapatkan penempatan terjamin di jaringan media kami (jumlah sesuai paket), halaman rilis dengan backlink, dan laporan pasca-distribusi.', 'Keduanya bekerja paling baik dengan cerita yang layak berita. Distribusi menghemat waktu, tidak menggantikan beritanya.'],
  li_close='Kami tidak mencantumkan harga di post karena paket bisa berubah. Halaman harga selalu menampilkan versi terbaru.',
  fb='Punya kabar untuk Q1? Imlek jatuh pada 6 Februari. Ini cara lebih cepat agar rilis Anda tayang sebelum libur 🧧')),
]

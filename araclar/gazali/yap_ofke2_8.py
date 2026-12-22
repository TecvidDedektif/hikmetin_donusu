# Gazâlî – Öfke, Kin ve Haset 2-8 (İhyâ 3/168-200): kitabın tamamlanması
# Kullanım: python3 yap_ofke2_8.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BURA = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BURA)

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

GRUP = 'Gazâlî – Öfke, Kin ve Haset'
KITAP = 'İhyâü Ulûmi’d-Dîn'
BASKI = 'sayfalar Dâru’l-Ma’rife baskısına göre (3. cilt)'
KILIT_NOT = 'Mecit kardeşin Gazâlî hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'
KAYNAK_ORTAK = [
    'Gazâlî, İhyâü Ulûmi’d-Dîn, Kitâbu Zemmi’l-Gadab ve’l-Hıkd ve’l-Hased (Dâru’l-Ma’rife, Beyrut, 3. cilt). Metin, Arapça aslından bizim yaptığımız sade bir çeviridir; bazı yerler kısaltılmıştır. Arapça dijital metin: OpenITI külliyatı (Shamela 9472).',
    'Hadislerin değerlendirmesi: Hâfız Irâkî, el-Muğnî an hamli’l-esfâr (İhyâ’daki hadislerin tahrici). Senedi zayıf olan rivayetler metne alınmadı.',
]
from ofke_veri_a import D2, D3, D4
from ofke_veri_b import D5, D6, D7, D8

ACIKLAMA_UST = '''/* ============================================================
   DERS: {baslik}

   Gazâlî – İhyâ, Kitâbu Zemmi’l-Gadab ve’l-Hıkd ve’l-Hased
   (Öfke, Kin ve Haset) dizisi.
   metin    : Gazâlî’nin Arapça aslından BİZİM çevirimiz. Yayınevi çevirileri
              telifli olduğu için kullanılmadı.
   Hadisler : Sadece sahih/sağlam olanlar (Irâkî’nin tahricine göre),
              kaynak olarak sadece kitap adı. Zayıf rivayetler alınmadı.
   ============================================================ */

'''
for v in (D2, D3, D4, D5, D6, D7, D8):
    d = {"id": v["id"], "grup": GRUP, "kitap": KITAP, "baski": BASKI,
         "baslik": v["baslik"], "ozet": v["ozet"],
         "kilit": {"kod": ozet(v["id"]), "not": KILIT_NOT},
         "okunus": v["okunus"], "bolumler": v["bolumler"], "sorular": v["sorular"],
         "kaynaklar": KAYNAK_ORTAK + v["kaynaklar_ek"]}
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))

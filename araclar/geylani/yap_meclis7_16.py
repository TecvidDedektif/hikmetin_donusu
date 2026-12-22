# Fethu'r-Rabbânî 7-16. meclis: ders dosyalarını üretir
# Kullanım: python3 yap_meclis7_16.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

GRUP = 'Geylânî – Fethu’r-Rabbânî'
KITAP = 'el-Fethu’r-Rabbânî'
BASKI = 'Arapça aslı: thk. es-Sâyih – Vehbe, Kahire'
KILIT_NOT = 'Mecit kardeşin Geylânî hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'
KAYNAK_ORTAK = [
    'Abdülkâdir Geylânî, el-Fethu’r-Rabbânî ve’l-Feyzu’r-Rahmânî (thk. Ahmed Abdurrahîm es-Sâyih – Tevfîk Ali Vehbe, Mektebetü’s-Sekâfeti’d-Dîniyye, Kahire). Arapça dijital metin: el-Mektebetü’ş-Şâmile, kitap no. 33136. Metin, Arapça aslından bizim yaptığımız sade bir çeviridir; anlaşılması zor birkaç yer kısaltılmıştır.',
    'Âyet mealleri de bizim çevirimizdir. Hadislerde sadece sahih ve sağlam olanlar, kitap adıyla verildi; sahih kaynaklarda bulunmayan rivayetler metne alınmadı.',
]
from fr_veri_a import D7, D8, D9, D10, D11
from fr_veri_b import D12, D13, D14, D15, D16

ACIKLAMA_UST = '''/* ============================================================
   DERS: {baslik}

   Abdülkâdir Geylânî – el-Fethu’r-Rabbânî dizisi (62 meclis).
   metin    : Geylânî’nin Arapça aslından BİZİM çevirimiz. Yayınevi çevirileri
              telifli olduğu için kullanılmadı. Gerekirse sadeleştirip kısalt.
   Hadisler : Sadece sahih/sağlam olanlar, kaynak olarak sadece kitap adı
              (Buhârî, Müslim, Tirmizî…). Zayıf rivayetler alınmadı.
   aciklama / ornek: Risale dersleriyle aynı yazım kuralı.
   ============================================================ */

'''
for v in (D7, D8, D9, D10, D11, D12, D13, D14, D15, D16):
    d = {"id": v["id"], "grup": GRUP, "kitap": KITAP, "baski": BASKI,
         "baslik": v["baslik"], "ozet": v["ozet"], "okunus": v["okunus"],
         "bolumler": v["bolumler"], "sorular": v["sorular"],
         "kaynaklar": KAYNAK_ORTAK + v["kaynaklar_ek"],
         "kilit": {"kod": ozet(v["id"]), "not": KILIT_NOT}}
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))

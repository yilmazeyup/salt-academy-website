"""İş ortağı eğitmen sayfalarını üretir: public/egitmenler/<adres>.html.

Sayfalar blogla aynı iskeleti kullanır (A görünümü, iki tasarımda ortak; menü ve alt bilgi galeri.html'den).
İlk eğitmen: Abdurrahman Özalp (Dış Ticaret Eğitimleri). Metin, eğitim listesi ve fotoğraf kendisinin 7 Aralık 2026'da
Ayla Hanım'a gönderdiği tanıtım yazısından, eğitim listesinden ve fotoğraflardan alındı; ICC unvanını kullanma izni
kendi mesajındadır ("ICC ünvanımı kullanabilirsiniz ... public dir").

Kullanım (depo kökünden): python3 -I tools/egitmen/olustur.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "blog"))
from olustur import OK, PUBLIC, SITE, attr, esc, iskelet, json_ld, sayfa  # noqa: E402

EGITMENLER = [{
    "adres": "abdurrahman-ozalp",
    "ad": "Abdurrahman Özalp",
    "unvan": "ICC Türkiye Bankacılık Komisyonu Başkanı",
    "alt_unvan": "Danışman, eğitimci, yazar",
    "program": "Dış Ticaret Eğitimleri",
    "foto": "egitmen-abdurrahman-ozalp",
    "foto_boy": (600, 709),
    "aciklama": "Abdurrahman Özalp: ICC Türkiye Bankacılık Komisyonu Başkanı; akreditif, garantiler, Incoterms ve dış ticaret "
                "ödeme yöntemleri eğitimleri. SALT Academy & Consulting iş ortağı eğitmeni.",
    "biyografi": [
        "Abdurrahman Özalp, SALT Academy &amp; Consulting'in iş ortağı eğitmeni olarak ihracat ve dış ticaret ekiplerine "
        "yönelik teknik eğitimler veriyor.",
        "1988'den itibaren özel bankaların dış ticaret bölümlerinde çalıştı, kambiyo yöneticiliği yaptı. 1998'den bu yana "
        "bankalara ve firmalara dış ticaret danışmanlığı yapıyor. 2000 yılında görev almaya başladığı ICC Türkiye Bankacılık "
        "Komisyonu'nun bugün başkanı; ICC'nin Paris merkezinde de çalışma gruplarında ve uzman bilirkişi listelerinde yer alıyor.",
        "ICC, Türkiye Bankalar Birliği, ihracatçı birlikleri, ticaret odaları, üniversiteler ve firmalara özel eğitim, seminer "
        "ve konferanslar veriyor. Yirmiden fazla yayımlanmış kitabı ve çok sayıda makalesi var. Çukurova Üniversitesi İktisadi ve "
        "İdari Bilimler Fakültesi Turizm İşletmeciliği mezunu.",
    ],
    "egitimler": [
        "Mal Teslim Yöntemleri (Incoterms 2020)",
        "Dış Ticaret ve Ödeme Yöntemleri",
        "Akreditif Ödeme Yöntemi",
        "Akreditif: UCP ve ISBP Kuralları",
        "Garantiler ve URDG Kuralları",
        "Standby ve ISP Kuralları",
        "Dış Ticarette Sahtekârlık ve Dolandırıcılık (Fraud)",
        "Akreditif ve Standby Rezerv Konuları",
        "ICC Görüşleri ve DOCDEX Kararları",
    ],
    "kitaplar": [
        ("Akreditif ve Rezerv", "ICC Yayınları, 2019"),
        ("Garantiler, URDG ve ISDGP Rehberi", "Türkmen Kitabevi, 2022"),
        ("Dış Ticarette Bunları Biliyor musunuz?", "Türkmen Kitabevi, 2021"),
        ("Uluslararası Ticaretin Finansmanı, Prensipleri ve Blockchain", "Türkmen Kitabevi, 2018"),
        ("Dış Ticarette Sahtecilik ve Dolandırıcılık", "Türkmen Kitabevi, 2016"),
        ("Ticaretin Mal Teslim ve Ödeme Yöntemleri", "Google Books, 2024"),
    ],
    "site": "https://www.abdurrahmanozalp.com",
}]

STIL = """  <style>
    .egitmen { display: grid; grid-template-columns: minmax(0, 260px) minmax(0, 1fr); gap: clamp(28px, 5vw, 56px); align-items: start; }
    .egitmen__foto { margin: 0; }
    .egitmen__foto img { width: 100%; height: auto; border-radius: 4px; display: block; }
    .egitmen__foto figcaption { margin-top: 10px; font-size: 0.85rem; color: var(--ink-600); line-height: 1.45; }
    .post-body .egitmen p:first-child { font-size: clamp(1.15rem, 1.5vw, 1.3rem); line-height: 1.6; color: var(--ink-900); }
    .kitap { display: block; color: var(--ink-600); font-size: 0.92rem; }
    @media (max-width: 720px) { .egitmen { grid-template-columns: 1fr; } .egitmen__foto { max-width: 280px; } }
  </style>"""


def egitmen_sayfasi(e, parcalar):
    ust, alt, betikler, fontlar, stil = parcalar
    url = f"{SITE}/egitmenler/{e['adres']}"
    w, h = e["foto_boy"]
    ld = {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": e["ad"],
        "jobTitle": e["unvan"],
        "description": e["aciklama"],
        "image": f"{SITE}/assets/img/{e['foto']}-1000.webp",
        "url": url,
        "sameAs": [e["site"]],
        "worksFor": {"@type": "Organization", "name": "SALT Academy & Consulting", "url": SITE + "/"},
    }
    bio = "\n".join(f"            <p>{p}</p>" for p in e["biyografi"])
    egitimler = "\n".join(f"            <li>{esc(x)}</li>" for x in e["egitimler"])
    kitaplar = "\n".join(f"            <li><strong>{esc(a)}</strong><span class=\"kitap\">{esc(b)}</span></li>" for a, b in e["kitaplar"])
    govde = f"""    <article class="post" aria-labelledby="egitmen-baslik">
      <header class="page-hero post-hero">
        <div class="post-hero__inner">
          <p class="eyebrow" data-hero style="--d:.05s"><a href="egitimler.html#dis-ticaret">Eğitmenlerimiz</a><span aria-hidden="true">·</span>{esc(e["program"])}</p>
          <h1 class="post-hero__title" id="egitmen-baslik" data-hero style="--d:.15s">{esc(e["ad"])}</h1>
          <p class="post-meta" data-hero style="--d:.3s"><span>{esc(e["unvan"])}</span><span aria-hidden="true">·</span><span>{esc(e["alt_unvan"])}</span></p>
        </div>
      </header>
      <div class="post-body-wrap">
        <div class="post-body">
          <div class="egitmen">
            <figure class="egitmen__foto">
              <img src="assets/img/{e["foto"]}-600.webp" srcset="assets/img/{e["foto"]}-600.webp 600w, assets/img/{e["foto"]}-1000.webp 1000w" sizes="(max-width: 720px) 280px, 260px" width="{w}" height="{h}" alt="{attr(e["ad"])}" loading="eager">
              <figcaption>{esc(e["ad"])}<br>{esc(e["unvan"])}</figcaption>
            </figure>
            <div>
{bio}
            </div>
          </div>
          <h2>Verdiği eğitimler</h2>
          <ul>
{egitimler}
          </ul>
          <p>Eğitimler ihracat ve dış ticaret ekiplerinin işine göre uyarlanır; çevrim içi ya da yüz yüze, kısa oturum, yarım gün veya tam gün olarak planlanabilir. Satış, müzakere ve müşteri iletişimi eğitimlerimizle birlikte bir program olarak da kurgulanabilir.</p>
          <h2>Kitaplarından seçmeler</h2>
          <ul>
{kitaplar}
          </ul>
          <p>Tüm kitapları, makaleleri ve danışmanlık konuları: <a href="{e["site"]}" target="_blank" rel="noopener">abdurrahmanozalp.com</a></p>
        </div>
      </div>
    </article>

    <section class="section cta-band" aria-labelledby="cta-baslik">
      <div class="container">
        <p class="eyebrow" data-reveal>Kuruma özel</p>
        <h2 class="h2 split" id="cta-baslik">Dış ticaret ekibiniz için <em>eğitim</em> planlayalım.</h2>
        <p class="lead" data-reveal>İhtiyacınızı bize yazın; konu, süre ve biçimi ekibinize göre birlikte belirleyelim.</p>
        <div class="post-cta__actions" data-reveal>
          <a class="btn btn--solid" href="index.html#iletisim" data-magnetic>Eğitim talep et
            {OK}
          </a>
          <a class="btn" href="egitimler.html#dis-ticaret" data-magnetic>Tüm programlar</a>
          <a class="btn" href="wa.html" target="_blank" rel="noopener" data-magnetic>WhatsApp'tan yazın</a>
        </div>
      </div>
    </section>"""
    baslik = f"{e['ad']} · {e['program']} | SALT Academy & Consulting"
    return sayfa(baslik=baslik, aciklama=e["aciklama"], url=url, og_tur="profile", og_baslik=baslik,
                 ek_head=json_ld(ld) + "\n" + STIL, ust=ust, govde=govde, alt=alt, betikler=betikler, fontlar=fontlar, stil=stil)


def main():
    parcalar = iskelet()
    hedef = PUBLIC / "egitmenler"
    hedef.mkdir(exist_ok=True)
    for e in EGITMENLER:
        (hedef / f"{e['adres']}.html").write_text(egitmen_sayfasi(e, parcalar), encoding="utf-8")
        print("yazıldı:", f"public/egitmenler/{e['adres']}.html")


if __name__ == "__main__":
    main()

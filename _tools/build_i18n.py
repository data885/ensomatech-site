#!/usr/bin/env python3
"""Generate 5-language static pages (TR, EN, DE, RU, AR) + sitemap.xml for ensomatech.com."""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "https://ensomatech.com"
FORM_UC = (
    "https://script.google.com/macros/s/"
    "AKfycbzqE3BDs7AerqoEzg09Fc51mz4zwODu-s0yB2YahgpCKMt5ktrq5copQDoAQX4YwbwhnQ/exec"
)
CSS_VER = "1221c"

LANG_ORDER = ["tr", "en", "de", "ru", "ar"]

LANG_META = {
    "tr": {"code": "TR", "name": "Türkçe", "path": "", "hreflang": "tr", "og_locale": "tr_TR", "dir": "ltr"},
    "en": {"code": "EN", "name": "English", "path": "en/", "hreflang": "en", "og_locale": "en_US", "dir": "ltr"},
    "de": {"code": "DE", "name": "Deutsch", "path": "de/", "hreflang": "de", "og_locale": "de_DE", "dir": "ltr"},
    "ru": {"code": "RU", "name": "Русский", "path": "ru/", "hreflang": "ru", "og_locale": "ru_RU", "dir": "ltr"},
    "ar": {"code": "AR", "name": "العربية", "path": "ar/", "hreflang": "ar", "og_locale": "ar_SA", "dir": "rtl"},
}


# Giriş kapısı: siteye girişte Yazılım / Endüstri seçimi. Yazılım sayfalarını build_yazilim.py üretir.
SW_PATH = {"tr": "yazilim/", "en": "en/software/", "de": "de/software/", "ru": "ru/software/", "ar": "ar/software/"}

GATE = {
    "tr": {"aria": "Bölüm seçimi", "q": "Hangi bölüme gitmek istersiniz?", "sw": "Yazılım", "sw_d": "Opselix, Kervan ve Yeni Şehir: iş yazılımı ve oyunlarımız.", "ind": "Endüstri", "ind_d": "Mühendislik, hassas talaşlı imalat ve HBOT Chamber Tech.", "go": "Gir"},
    "en": {"aria": "Choose a division", "q": "Which division are you looking for?", "sw": "Software", "sw_d": "Opselix, Kervan and Yeni Şehir: our business software and games.", "ind": "Industry", "ind_d": "Engineering, precision machining and HBOT Chamber Tech.", "go": "Enter"},
    "de": {"aria": "Bereich wählen", "q": "Welchen Bereich suchen Sie?", "sw": "Software", "sw_d": "Opselix, Kervan und Yeni Şehir: unsere Unternehmenssoftware und Spiele.", "ind": "Industrie", "ind_d": "Engineering, Präzisionszerspanung und HBOT Chamber Tech.", "go": "Öffnen"},
    "ru": {"aria": "Выбор направления", "q": "Какое направление вас интересует?", "sw": "Программное обеспечение", "nav": "ПО", "sw_d": "Opselix, Kervan и Yeni Şehir: наше бизнес-ПО и игры.", "ind": "Промышленность", "ind_d": "Инжиниринг, точная мехобработка и HBOT Chamber Tech.", "go": "Перейти"},
    "ar": {"aria": "اختيار القسم", "q": "أي قسم تبحث عنه؟", "sw": "البرمجيات", "sw_d": "Opselix و Kervan و Yeni Şehir: برمجيات الأعمال والألعاب.", "ind": "الصناعة", "ind_d": "الهندسة والتشغيل الدقيق و HBOT Chamber Tech.", "go": "دخول"},
}

CONTENT: dict[str, dict] = {
    "tr": {
        "title": "Ensoma Tech | Mühendislik, Yazılım ve Hassas Talaşlı İmalat — Tuzla, İstanbul",
        "desc": "Ensoma Tech; mekanik tasarım, tersine mühendislik, FEA analizi, otomasyon yazılımı ve hassas CNC talaşlı imalatı tek çatı altında yürütür. Hidrolik silindir, özel kam, mil ve yedek parça imalatı.",
        "og_title": "Ensoma Tech — Tasarımdan talaşa, tek çatı altında",
        "og_desc": "Mekanik tasarım, yazılım ve hassas talaşlı imalat. Hidrolik silindir, özel kam, mil ve endüstriyel yedek parça.",
        "ld_desc": "Mekanik tasarım, tersine mühendislik, otomasyon yazılımı ve hassas CNC talaşlı imalat.",
        "ld_country": "TR",
        "skip": "İçeriğe geç",
        "home_aria": "Ensoma Tech anasayfa",
        "menu_aria": "Menü",
        "nav_aria": "Ana menü",
        "lang_aria": "Dil seçimi",
        "nav": ["Kurumsal", "Mühendislik", "Talaşlı İmalat", "HBOT Chamber Tech", "Teklif Alın"],
        "hero_h1": 'Tasarımdan talaşa, <em>tek çatı</em> altında<span class="o">.</span>',
        "hero_lead": "Ensoma Tech; mekanik tasarım, simülasyon ve tersine mühendislik gücünü modern talaşlı imalat altyapısıyla birleştirir. Endüstriyel makina ve yüksek hassasiyetli mekanik sistemleri çizimden montaja kadar kendi bünyesinde üretir.",
        "cta_primary": "Teknik resminizi gönderin",
        "cta_secondary": "İmalat kabiliyetleri",
        "svg_stroke": "STROK 146",
        "svg_chromed": "Ra 0,2 · SERT KROM",
        "svg_honed": "HONLANMIŞ BORU",
        "svg_cyl": "HİDROLİK SİLİNDİR",
        "svg_sec": "KESİT A–A",
        "svg_scale": "ÖLÇEK 1:2",
        "svg_rep": "TEMSİLİ ÇİZİM",
        "strip": [
            ("Birikim", "35+ yıl", "talaşlı imalat tecrübesi"),
            ("Tezgâh", "3 & 4 eksen CNC", "işleme merkezi, torna, taşlama"),
            ("Yapı", "Tek çatı", "tasarım, yazılım ve imalat"),
            ("Konum", "Tuzla, İstanbul", "Aydıntepe"),
        ],
        "disc_eye": "Ne yapıyoruz",
        "disc_h2": "Üç disiplin, tek sorumlu.",
        "disc_lead": "Çizen, yazan ve üreten ekip aynı çatı altında. Parça, tasarım ofisinden tezgâha giderken el değiştirmez.",
        "disc": [
            ("01 — ENGINEERING", "Mühendislik", "3D CAD/CAM mekanik tasarım, sonlu elemanlar analizi (FEA), tersine mühendislik ve AR-GE çalışmaları.", ["SolidWorks", "FEA", "CMM / optik ölçüm"]),
            ("02 — SOFTWARE", "Yazılım & Otomasyon", "Endüstriyel PLC ve HMI panelleri, IoT telemetri kartları ve Android tabanlı cihaz kontrol yazılımları şirket içinde geliştirilir.", ["PLC", "HMI", "IoT", "Android"]),
            ("03 — MACHINERY", "İmalat", "3 ve 4 eksen CNC işleme merkezleri, CNC torna ve silindirik taşlama ile hidrolik silindir ve hassas parça imalatı.", ["CNC freze", "CNC torna", "Taşlama"]),
        ],
        "about_alt": "Ensoma Tech imalat atölyesi",
        "about_cap": "İMALAT ATÖLYESİ",
        "about_eye": "Kurumsal",
        "about_h2": "Tecrübeyle şekillenen, teknolojiyle hızlanan bir atölye.",
        "about_p1": "Ensoma Tech; güncel üretim teknolojilerini kullanarak yüksek hassasiyetli talaşlı imalat ve mühendislik hizmeti sunan bir teknoloji kuruluşudur.",
        "about_p2": "35 yılı aşkın endüstriyel üretim birikimini taşıyan talaşlı imalat altyapımız ve mühendislik kadromuzla; sanayinin ihtiyaç duyduğu kritik makina parçalarını, hidrolik silindirleri ve özel tahrik sistemlerini kendi bünyemizde üretiyoruz.",
        "about_facts": [
            ("Yerli mühendislik", "Tasarım, otomasyon, yazılım ve imalat süreçleri tek çatı altında yürütülür."),
            ("Kalite", "ISO 9001:2015 kalite standardı; hammadde kabulünden nihai montaja kadar boyutsal ve fonksiyonel kontrol."),
            ("Tescilli marka", 'Hiperbarik oksijen kabinleri: <a href="#markamiz-hbot" style="border-bottom:1px solid currentColor">HBOT Chamber Tech</a>.'),
        ],
        "eng_eye": "Mühendislik ve AR-GE",
        "eng_h2": "Fikirden çalışan makinaya.",
        "eng_lead": "Elinizde yalnızca bir ihtiyaç, bir numune ya da hasarlı bir parça olabilir. Gerisini biz çizer, hesaplar, dener ve üretiriz.",
        "eng_rows": [
            ("01", "Mühendislik & 3D Tasarım", "Mekanik Tasarım & 3D CAD/CAM", "Karmaşık makina gövdeleri, özel tahrik düzenekleri ve basınçlı sistemlerin imalata hazır 3D tasarımı ve teknik resimlendirilmesi."),
            ("02", "Mühendislik & 3D Tasarım", "Tersine Mühendislik", "Yurt dışından temini uzun süren veya maliyeti yüksek kritik parçaların, numune ya da hasarlı parçadan optik/CMM ölçümle imalat modeline dönüştürülmesi."),
            ("03", "Mühendislik & 3D Tasarım", "FEA Mukavemet & Basınç Analizleri", "Yüksek basınçta çalışan silindirler, hazneler ve dinamik yük taşıyan şaseler için gerilme, deformasyon ve yorulma ömrü simülasyonları."),
            ("04", "Diğer Talepler", "Gömülü Yazılım & Otomasyon", "Endüstriyel PLC, HMI dokunmatik operatör panelleri, IoT telemetri kartları ve Android tabanlı cihaz kontrol yazılımlarının şirket içi geliştirilmesi."),
            ("05", "Diğer Talepler", "Prototipleme & Fonksiyonel Testler", "Yeni geliştirilen makina ve mekanizmaların çalışan prototipleri, döngü testleri, basınç dayanım kontrolleri ve sertifikasyon hazırlığı."),
            ("06", "Diğer Talepler", "Anahtar Teslim Makina İmalatı", "İhtiyaca özel üretim hatları, test düzenekleri ve endüstriyel makinalar; mekanik imalattan otomasyona ve sahada devreye almaya kadar."),
        ],
        "mfg_eye": "İmalat kabiliyetleri",
        "mfg_h2": "Talaşlı imalat ve özel parça üretimi.",
        "mfg_lead": "Teknik resme ya da numuneye göre; tek parçadan seriye, ham malzemeden taşlanmış yüzeye kadar.",
        "caps": [
            {"img": "silindir.webp", "alt": "Hidrolik silindir", "code": "A.01", "title": "Hidrolik Silindir İmalat & Revizyonu", "desc": "Özel ebat ve strokta tek ve çift etkili yüksek basınç silindirlerinin sıfırdan imalatı; honlanmış boru, krom kaplı taşlanmış mil ve sızdırmazlık revizyonu.", "tag": "Sanayi ve iş makinaları"},
            {"img": "kam.webp", "alt": "Özel tasarım kamlar", "code": "A.02", "title": "Özel Tasarım Kamlar", "desc": "Otomatik dolum, paketleme ve montaj hatları için ebüşör kamları, dairesel hareket kamları, M kamlar ve tabla döndürme mekanizmaları.", "tag": "Dolum ve paketleme"},
            {"bp": "brake", "code": "A.03", "title": "Elektromanyetik Fren & Kavrama", "desc": "Yay baskılı frenler, akım baskılı frenler ve kavramalar ile tozlu gergi kontrol sistemleri; güvenli duruş ve tork aktarımı için.", "tag": "Tork ve güvenlik"},
            {"img": "ekstruder.webp", "alt": "Ekstruder vida ve kovan parçaları", "code": "A.04", "title": "Ekstruder Kovan & Özel Miller", "desc": "Plastik ve kauçuk ekstrüzyon hatları için aşınmaya dayanıklı özel alaşımlı ekstruder vida, kovan ve tahrik milleri.", "tag": "Islah çelikleri"},
            {"bp": "shaft", "code": "A.05", "title": "Hassas Taşlanmış Pim, Burç ve Miller", "desc": "İndüksiyonla sertleştirilmiş çelik miller, ağır yük mafsal pimleri ve dar toleranslı burçların silindirik taşlama ile işlenmesi.", "tag": "Yüzey kalitesi"},
            {"bp": "spare", "code": "A.06", "title": "Endüstriyel Yedek Parça İmalatı", "desc": "Dolum makinaları, tekstil, cam işleme ve ağır sanayi tesisleri için teknik resme veya numuneye göre seri ve özel yedek parça.", "tag": "Hızlı teslimat"},
        ],
        "park_h3": "Tezgâh ve ölçüm altyapısı",
        "park": [
            ("3 eksen CNC işleme merkezi", "Frezeleme"),
            ("4 eksen CNC işleme merkezi", "Frezeleme"),
            ("CNC torna", "Tornalama"),
            ("Silindirik taşlama", "Taşlama"),
            ("Optik / CMM ölçüm", "Kalite kontrol"),
        ],
        "proc_h3": "Nasıl çalışıyoruz",
        "steps": [
            ("Talep", "Teknik resim, 3D model ya da numune parçayı iletin."),
            ("İnceleme", "Mühendislik ekibi imal edilebilirliği değerlendirir, teklif verir."),
            ("İmalat", "Parça kendi tezgâhlarımızda işlenir, gerekiyorsa taşlanır."),
            ("Kontrol", "Boyutsal ve fonksiyonel kontrolün ardından teslim edilir."),
        ],
        "sec_label": "Hizmet verdiğimiz sektörler",
        "sectors": ["Dolum", "Cam", "Tekstil", "Liman", "Medikal", "Plastik & kauçuk"],
        "hbot_eye": "Tescilli markamız",
        "hbot_h2": "Mühendisliğimizin vitrini: <span>hiperbarik oksijen kabinleri.</span>",
        "hbot_lead": "Ensoma Tech'in tasarım, basınç mukavemet analizi ve otomasyon kabiliyetiyle hayata geçirilen HBOT Chamber Tech; kliniklerden spor performans merkezlerine ve özel konutlara uzanan altı modelden oluşur.",
        "hbot_sys": ["CityOS™ — Android arayüz", "CityConnect™ — uzaktan izleme", "CityGuard™ — çok kademeli güvenlik"],
        "hbot_models": [
            ("oslo.webp", "HBOT Oslo kabini", "OSLO", "1 kişi · yatay · 1.3–1.5 ATA", "Medikal ortopedik yataklı, CitySilent ultra sessiz (<60 dB) yatay kabin."),
            ("dubai.webp", "HBOT Dubai kabini", "DUBAI", "1 kişi · oturma · 1.3–1.5 ATA", "Ev, klinik ve ofis için tasarlanmış kompakt, çift dokunmatik ekranlı dikey kabin."),
            ("tokyo.webp", "HBOT Tokyo kabini", "TOKYO", "2 kişi · çift koltuk · 1.3–1.5 ATA", "Eşler veya hasta-refakatçi kullanımı için çift oturma düzeni ve panoramik pencereler."),
            ("tokyo.webp", "HBOT Tokyo Plus kabini", "TOKYO PLUS", "2–4 kişi · kurumsal · 2.0–3.0 ATA", "Klinikler ve profesyonel spor kulüpleri için yüksek çalışma basıncına uygun, yapılandırılabilir model."),
            ("milano.webp", "HBOT Milano kabini", "MILANO", "4 kişi · VIP küp · 2.0–6.0 ATA", "Ferah küp formu, kapitone deri iç mekân, LED aydınlatma ve dört kişilik lounge konforu."),
            ("geneva.webp", "HBOT Geneva kabini", "GENEVA", "6–12 kişi · hastane sınıfı · 3.0–6.0 ATA", "Sağlık kuruluşları için sedye girişine uygun, modüler genişlemeye hazır büyük kapasiteli sistem."),
        ],
        "hbot_foot": "Model yapılandırması, renk seçenekleri ve teknik özellikler için markanın kendi sitesini ziyaret edin.",
        "hbot_url": "https://hbotchambertech.com/",
        "cnt_eye": "İletişim",
        "cnt_h2": "Parçanızı konuşalım.",
        "cnt_lead": "Teknik resminizi, 3D modelinizi ya da numune fotoğrafını gönderin; mühendislik ekibimiz inceleyip size dönsün.",
        "cnt_labels": ["Adres", "Telefon", "WhatsApp", "E-posta", "Marka"],
        "address_html": "Aydıntepe Mah. Hudut Sok. No:1/4<br>Tuzla / İstanbul",
        "wa_cta": "WhatsApp'tan yazın",
        "wa_text": "Merhaba, Ensoma Tech sitesinden yazıyorum.",
        "form_h3": "Proje ve teklif talebi",
        "form_note": "Talebiniz doğrudan mühendislik ekibimize ulaşır. Teknik resim ve dosyalarınızı size döneceğimiz e-postaya ya da WhatsApp'a ekleyebilirsiniz.",
        "hp_label": "Web siteniz",
        "f_name": "Adınız soyadınız *",
        "f_name_ph": "Ad Soyad",
        "f_comp": "Firma",
        "f_comp_ph": "Firma adı",
        "f_email": "E-posta *",
        "f_email_ph": "ornek@sirketiniz.com",
        "f_tel": "Telefon",
        "f_tel_ph": "05xx xxx xx xx",
        "f_topic": "İlgilendiğiniz alan",
        "topics": [
            "Mühendislik & 3D Tasarım",
            "Hassas CNC Talaşlı İmalat",
            "Hidrolik Silindir İmalat / Revizyon",
            "Özel Kamlar & Hareket Parçaları",
            "Diğer Talepler",
        ],
        "f_msg": "Talep detayları *",
        "f_msg_ph": "Parça, malzeme, adet, tolerans ve termin bilgisi…",
        "f_btn": "Talebi gönder",
        "f_sending": "Gönderiliyor…",
        "f_sent": "Talebiniz bize ulaştı. Mühendislik ekibimiz inceleyip size dönecek.",
        "f_mail_subj": "Teklif talebi — ",
        "f_mail_labels": ["Ad Soyad", "Firma", "E-posta", "Telefon", "İlgilenilen alan"],
        "f_mail_fb": "E-posta uygulamanızda ileti hazırlandı. Açılmadıysa talebinizi doğrudan info@ensomatech.com adresine gönderebilirsiniz.",
        "ftr_desc": "Mühendislik, hassas talaşlı imalat ve endüstriyel makina çözümlerinde sanayi çözüm ortağınız.",
        "ftr_h_menu": "Menü",
        "ftr_h_items": "İmalat kalemleri",
        "ftr_items": ["CNC frezeleme & torna", "Hidrolik silindir", "Özel tasarım kamlar", "Elektromanyetik frenler", "Ekstruder kovan & vida", "Silindirik taşlama"],
        "ftr_h_cnt": "İletişim",
        "ftr_copy": "© 2026 Ensoma Tech Mühendislik San. ve Tic. Tüm hakları saklıdır.",
    },
    "en": {
        "title": "Ensoma Tech | Mechanical Engineering, Software & Precision CNC — Istanbul",
        "desc": "Ensoma Tech unites 3D CAD/CAM mechanical design, reverse engineering, FEA, industrial automation software, and precision CNC machining under one roof in Tuzla, Istanbul.",
        "og_title": "Ensoma Tech — From design to machined precision, under one roof",
        "og_desc": "Mechanical engineering, embedded automation, and precision CNC machining: hydraulic cylinders, custom cams, extruder barrels, and industrial spare parts.",
        "ld_desc": "Mechanical design, reverse engineering, automation software, and precision CNC machining.",
        "ld_country": "TR",
        "skip": "Skip to content",
        "home_aria": "Ensoma Tech home",
        "menu_aria": "Menu",
        "nav_aria": "Primary navigation",
        "lang_aria": "Language switcher",
        "nav": ["Company", "Engineering", "CNC Machining", "HBOT Chamber Tech", "Request Quote"],
        "hero_h1": 'From design to chip, <em>under one</em> roof<span class="o">.</span>',
        "hero_lead": "Ensoma Tech brings mechanical engineering, simulation, and reverse engineering together with modern precision CNC machining. We engineer and manufacture industrial machinery and tight-tolerance components in-house from drawing to assembly.",
        "cta_primary": "Send your drawing",
        "cta_secondary": "Machining capabilities",
        "svg_stroke": "STROKE 146",
        "svg_chromed": "Ra 0.2 · HARD CHROME",
        "svg_honed": "HONED TUBE",
        "svg_cyl": "HYDRAULIC CYLINDER",
        "svg_sec": "SECTION A–A",
        "svg_scale": "SCALE 1:2",
        "svg_rep": "REPRESENTATIVE DRAWING",
        "strip": [
            ("Heritage", "35+ years", "precision machining experience"),
            ("Equipment", "3 & 4-axis CNC", "machining centers, turning, grinding"),
            ("Structure", "One roof", "design, software & manufacturing"),
            ("Location", "Tuzla, Istanbul", "Aydıntepe Industrial Zone"),
        ],
        "disc_eye": "What we do",
        "disc_h2": "Three disciplines, single accountability.",
        "disc_lead": "The team that designs, programs, and machines works under one roof. Components never lose tolerance between separate contractors.",
        "disc": [
            ("01 — ENGINEERING", "Engineering", "3D CAD/CAM mechanical design, finite element analysis (FEA), reverse engineering, and industrial R&D.", ["SolidWorks", "FEA", "CMM / optical inspection"]),
            ("02 — SOFTWARE", "Software & Automation", "Industrial PLC and HMI operator panels, IoT telemetry boards, and Android control software developed in-house.", ["PLC", "HMI", "IoT", "Android"]),
            ("03 — MACHINERY", "Manufacturing", "3 and 4-axis CNC machining centers, CNC turning, and cylindrical grinding for hydraulic cylinders and precision parts.", ["CNC milling", "CNC turning", "Grinding"]),
        ],
        "about_alt": "Ensoma Tech manufacturing facility",
        "about_cap": "MANUFACTURING FACILITY",
        "about_eye": "Company",
        "about_h2": "A precision workshop shaped by experience and accelerated by technology.",
        "about_p1": "Ensoma Tech is an engineering and manufacturing company delivering tight-tolerance CNC machining, mechanical design, and automation solutions.",
        "about_p2": "Backed by over 35 years of industrial machining heritage and an integrated engineering team, we manufacture critical machine components, hydraulic cylinders, and custom motion systems in-house.",
        "about_facts": [
            ("In-house engineering", "Design, automation, software, and machining are executed together under one roof."),
            ("Quality", "ISO 9001:2015 quality standard; dimensional and functional inspection from raw material to final assembly."),
            ("Registered brand", 'Hyperbaric oxygen chambers: <a href="#markamiz-hbot" style="border-bottom:1px solid currentColor">HBOT Chamber Tech</a>.'),
        ],
        "eng_eye": "Engineering & R&D",
        "eng_h2": "From concept to running machine.",
        "eng_lead": "You may only have a requirement, a worn sample, or a damaged component. We model, simulate, prototype, and machine the rest.",
        "eng_rows": [
            ("01", "Engineering & 3D Design", "Mechanical Design & 3D CAD/CAM", "Production-ready 3D modeling and manufacturing drawings for machine frames, custom drive assemblies, and pressure vessels."),
            ("02", "Engineering & 3D Design", "Reverse Engineering", "Converting hard-to-source or damaged OEM parts into exact CAD and CNC manufacturing models using optical and CMM measurement."),
            ("03", "Engineering & 3D Design", "FEA Strength & Pressure Analysis", "Stress, deformation, and fatigue-life simulations for high-pressure cylinders, chambers, and dynamically loaded structures."),
            ("04", "Other Requests", "Embedded Software & Automation", "In-house development of industrial PLC logic, HMI touch panels, IoT telemetry modules, and Android-based machine interfaces."),
            ("05", "Other Requests", "Prototyping & Functional Testing", "Working mechanical prototypes, cycle endurance testing, pressure integrity verification, and certification preparation."),
            ("06", "Other Requests", "Turnkey Machine Building", "Custom production lines, test benches, and industrial machinery from mechanical fabrication through automation and commissioning."),
        ],
        "mfg_eye": "Manufacturing capabilities",
        "mfg_h2": "CNC machining & custom component production.",
        "mfg_lead": "To technical drawing or sample; from single prototypes to repeat series, raw billet to cylindrical ground finish.",
        "caps": [
            {"img": "silindir.webp", "alt": "Hydraulic cylinder", "code": "A.01", "title": "Hydraulic Cylinder Manufacturing & Revision", "desc": "Custom-bore and stroke single- and double-acting high-pressure cylinders; honed tubes, hard-chromed ground rods, and full seal rebuilds.", "tag": "Heavy & industrial machinery"},
            {"img": "kam.webp", "alt": "Custom machined cams", "code": "A.02", "title": "Custom-Engineered Cams", "desc": "Barrel cams, indexing cams, radial motion cams, and rotary indexing mechanisms for high-speed filling, packaging, and assembly lines.", "tag": "Filling & packaging"},
            {"bp": "brake", "code": "A.03", "title": "Electromagnetic Brakes & Clutches", "desc": "Spring-applied brakes, power-engaged brakes and clutches, and magnetic powder tension controls for reliable torque transfer and safe stopping.", "tag": "Torque & safety"},
            {"img": "ekstruder.webp", "alt": "Extruder screw and barrel components", "code": "A.04", "title": "Extruder Barrels & Special Shafts", "desc": "Wear-resistant alloy steel extruder screws, barrels, and heavy drive shafts built for plastic and rubber extrusion lines.", "tag": "Alloy & nitrided steels"},
            {"bp": "shaft", "code": "A.05", "title": "Precision-Ground Pins, Bushings & Shafts", "desc": "Induction-hardened shafts, heavy-duty pivot pins, and tight-tolerance bushings finished via precision cylindrical grinding.", "tag": "Surface & roundness"},
            {"bp": "spare", "code": "A.06", "title": "Industrial Spare Parts Manufacturing", "desc": "Series and custom replacement parts for filling, textile, glass processing, and port machinery to drawing or sample.", "tag": "Responsive lead times"},
        ],
        "park_h3": "Machining & metrology infrastructure",
        "park": [
            ("3-axis CNC machining center", "Milling"),
            ("4-axis CNC machining center", "Milling"),
            ("CNC turning center", "Turning"),
            ("Cylindrical grinder", "Precision grinding"),
            ("Optical / CMM inspection", "Quality control"),
        ],
        "proc_h3": "How we work",
        "steps": [
            ("Inquiry", "Send your technical drawing, 3D CAD file, or sample part."),
            ("Review", "Our engineers review manufacturability and issue a quotation."),
            ("Machining", "Components are machined and precision-ground in-house."),
            ("Inspection", "Delivered after full dimensional and functional verification."),
        ],
        "sec_label": "Industries we serve",
        "sectors": ["Filling & Packaging", "Glass", "Textiles", "Ports & Heavy", "Medical", "Plastics & Rubber"],
        "hbot_eye": "Our proprietary brand",
        "hbot_h2": "Showcase of our engineering: <span>hyperbaric chambers.</span>",
        "hbot_lead": "Engineered and automated by Ensoma Tech—combining pressure vessel design, FEA validation, and embedded software—HBOT Chamber Tech spans six models for clinics, recovery centers, and private residences.",
        "hbot_sys": ["CityOS™ — Android interface", "CityConnect™ — remote telemetry", "CityGuard™ — multi-stage safety"],
        "hbot_models": [
            ("oslo.webp", "HBOT Oslo chamber", "OSLO", "1 person · horizontal · 1.3–1.5 ATA", "Orthopedic medical mattress and ultra-quiet CitySilent™ (<60 dB) horizontal chamber."),
            ("dubai.webp", "HBOT Dubai chamber", "DUBAI", "1 person · seated · 1.3–1.5 ATA", "Compact vertical chamber with dual touchscreens for home, clinic, and office."),
            ("tokyo.webp", "HBOT Tokyo chamber", "TOKYO", "2 persons · dual seat · 1.3–1.5 ATA", "Dual-seating panoramic chamber for paired sessions or attendant support."),
            ("tokyo.webp", "HBOT Tokyo Plus chamber", "TOKYO PLUS", "2–4 persons · commercial · 2.0–3.0 ATA", "Configurable higher-pressure chamber built for clinics and sports clubs."),
            ("milano.webp", "HBOT Milano chamber", "MILANO", "4 persons · VIP cube · 2.0–6.0 ATA", "Spacious architectural cube with quilted leather interior and four-seat lounge comfort."),
            ("geneva.webp", "HBOT Geneva chamber", "GENEVA", "6–12 persons · hospital class · 3.0–6.0 ATA", "Modular multiplace hospital chamber with stretcher access and scalable capacity."),
        ],
        "hbot_foot": "Visit the dedicated brand website for model configurations, finishes, and technical specifications.",
        "hbot_url": "https://hbotchambertech.com/en/",
        "cnt_eye": "Contact",
        "cnt_h2": "Let's discuss your component.",
        "cnt_lead": "Send your technical drawing, 3D model, or sample photos; our engineering team will review and respond promptly.",
        "cnt_labels": ["Address", "Phone", "WhatsApp", "Email", "Brand"],
        "address_html": "Aydıntepe Mah. Hudut Sok. No:1/4<br>Tuzla / Istanbul, Türkiye",
        "wa_cta": "Chat on WhatsApp",
        "wa_text": "Hello, I am writing from the Ensoma Tech website.",
        "form_h3": "Project & quotation request",
        "form_note": "Your request goes directly to our engineering team. You can attach technical drawings or CAD files via email or WhatsApp once we reply.",
        "hp_label": "Website",
        "f_name": "Full name *",
        "f_name_ph": "Your name",
        "f_comp": "Company",
        "f_comp_ph": "Company name",
        "f_email": "Email *",
        "f_email_ph": "name@company.com",
        "f_tel": "Phone",
        "f_tel_ph": "+44 / +1 ...",
        "f_topic": "Area of interest",
        "topics": [
            "Engineering & 3D Design",
            "Precision CNC Machining",
            "Hydraulic Cylinder Mfg / Revision",
            "Custom Cams & Motion Parts",
            "Other Requests",
        ],
        "f_msg": "Project details *",
        "f_msg_ph": "Part description, material, quantity, tolerances, and target lead time…",
        "f_btn": "Send inquiry",
        "f_sending": "Sending…",
        "f_sent": "Your inquiry has been received. Our engineering team will review it and reply shortly.",
        "f_mail_subj": "Quotation request — ",
        "f_mail_labels": ["Full name", "Company", "Email", "Phone", "Area of interest"],
        "f_mail_fb": "A draft has been prepared in your email app. If it did not open, please email info@ensomatech.com directly.",
        "ftr_desc": "Your integrated industrial partner for mechanical engineering, precision CNC machining, and custom machinery.",
        "ftr_h_menu": "Navigation",
        "ftr_h_items": "Capabilities",
        "ftr_items": ["CNC milling & turning", "Hydraulic cylinders", "Custom cams", "Electromagnetic brakes", "Extruder barrels & screws", "Cylindrical grinding"],
        "ftr_h_cnt": "Contact",
        "ftr_copy": "© 2026 Ensoma Tech Engineering & Machinery. All rights reserved.",
    },
    "de": {
        "title": "Ensoma Tech | Maschinenbau, Software & Präzisions-CNC — Istanbul",
        "desc": "Ensoma Tech vereint 3D-CAD/CAM-Konstruktion, Reverse Engineering, FEM-Analysen, Automatisierungssoftware und präzise CNC-Zerspanung unter einem Dach in Tuzla, Istanbul.",
        "og_title": "Ensoma Tech — Von der Konstruktion bis zum Span, alles unter einem Dach",
        "og_desc": "Maschinenbau, Automatisierung und Präzisions-CNC-Fertigung: Hydraulikzylinder, Kurvenscheiben, Extruderzylinder und industrielle Ersatzteile.",
        "ld_desc": "Mechanische Konstruktion, Reverse Engineering, Automatisierungssoftware und präzise CNC-Fertigung.",
        "ld_country": "TR",
        "skip": "Zum Inhalt springen",
        "home_aria": "Ensoma Tech Startseite",
        "menu_aria": "Menü",
        "nav_aria": "Hauptnavigation",
        "lang_aria": "Sprachauswahl",
        "nav": ["Unternehmen", "Engineering", "CNC-Fertigung", "HBOT Chamber Tech", "Angebot anfragen"],
        "hero_h1": 'Von der Konstruktion bis zum Span, <em>alles unter</em> einem Dach<span class="o">.</span>',
        "hero_lead": "Ensoma Tech verbindet mechanische Konstruktion, Simulation und Reverse Engineering mit moderner CNC-Zerspanung. Wir entwickeln und fertigen Sondermaschinen und Präzisionsbauteile von der Zeichnung bis zur Montage im eigenen Haus.",
        "cta_primary": "Zeichnung senden",
        "cta_secondary": "Fertigungsmöglichkeiten",
        "svg_stroke": "HUB 146",
        "svg_chromed": "Ra 0,2 · HARTCHROM",
        "svg_honed": "GEHONTES ROHR",
        "svg_cyl": "HYDRAULIKZYLINDER",
        "svg_sec": "SCHNITT A–A",
        "svg_scale": "MASSSTAB 1:2",
        "svg_rep": "SYMBOLZEICHNUNG",
        "strip": [
            ("Erfahrung", "35+ Jahre", "Kompetenz in der Zerspanung"),
            ("Maschinenpark", "3- & 4-Achs-CNC", "Bearbeitungszentren, Drehen, Schleifen"),
            ("Struktur", "Ein Dach", "Konstruktion, Software & Fertigung"),
            ("Standort", "Tuzla, Istanbul", "Industriegebiet Aydıntepe"),
        ],
        "disc_eye": "Leistungsspektrum",
        "disc_h2": "Drei Disziplinen, ein Ansprechpartner.",
        "disc_lead": "Konstruktion, Steuerungstechnik und Fertigung arbeiten unter einem Dach — ohne Reibungsverluste zwischen verschiedenen Zulieferern.",
        "disc": [
            ("01 — ENGINEERING", "Engineering", "3D-CAD/CAM-Konstruktion, Finite-Elemente-Analysen (FEM), Reverse Engineering und industrielle F&E.", ["SolidWorks", "FEM / FEA", "KMG / optische Messung"]),
            ("02 — SOFTWARE", "Software & Automation", "Industrielle SPS- und HMI-Steuerungen, IoT-Telemetriemodule und Android-Bedienoberflächen aus eigener Entwicklung.", ["SPS / PLC", "HMI", "IoT", "Android"]),
            ("03 — MACHINERY", "Fertigung", "3- und 4-Achs-CNC-Fräszentren, CNC-Drehmaschinen und Rundschleifen für Hydraulikzylinder und Präzisionsteile.", ["CNC-Fräsen", "CNC-Drehen", "Rundschleifen"]),
        ],
        "about_alt": "Ensoma Tech Fertigungswerk",
        "about_cap": "FERTIGUNGSWERK",
        "about_eye": "Unternehmen",
        "about_h2": "Ein Präzisionsbetrieb, geprägt von Erfahrung und beschleunigt durch Technologie.",
        "about_p1": "Ensoma Tech ist ein Technologieunternehmen für hochpräzise Zerspanung, mechanische Konstruktion und industrielle Automatisierung.",
        "about_p2": "Auf Basis von über 35 Jahren industrieller Fertigungserfahrung fertigen wir kritische Maschinenkomponenten, Hydraulikzylinder und kundenspezifische Antriebselemente komplett im eigenen Haus.",
        "about_facts": [
            ("Eigenentwicklung", "Konstruktion, Automatisierung, Software und Zerspanung laufen nahtlos unter einem Dach."),
            ("Qualität", "Qualitätsstandard ISO 9001:2015; Maß- und Funktionsprüfung vom Rohmaterial bis zur Endmontage."),
            ("Eigene Marke", 'Hyperbare Sauerstoffkammern: <a href="#markamiz-hbot" style="border-bottom:1px solid currentColor">HBOT Chamber Tech</a>.'),
        ],
        "eng_eye": "Engineering & F&E",
        "eng_h2": "Von der Idee zur laufenden Maschine.",
        "eng_lead": "Oft genügt eine Anforderung, ein Muster oder ein beschädigtes Altteil. Den Rest konstruieren, berechnen, testen und fertigen wir.",
        "eng_rows": [
            ("01", "Engineering & 3D-Konstruktion", "Mechanische Konstruktion & 3D CAD/CAM", "Fertigungsgerechte 3D-Konstruktion und Zeichnungserstellung für Maschinengestelle, Sonderantriebe und Druckbehälter."),
            ("02", "Engineering & 3D-Konstruktion", "Reverse Engineering", "Optische und KMG-Vermessung von schwer beschaffbaren oder verschlissenen OEM-Teilen zur exakten Nachfertigung."),
            ("03", "Engineering & 3D-Konstruktion", "FEM-Festigkeits- & Druckanalysen", "Spannungs-, Verformungs- und Lebensdauersimulationen für Hochdruckzylinder, Druckkammern und dynamisch belastete Rahmen."),
            ("04", "Weitere Anfragen", "Embedded Software & Automatisierung", "Eigene Entwicklung von SPS-Logik, HMI-Touchpanels, IoT-Telemetrieplatinen und Android-Steuerungssoftware."),
            ("05", "Weitere Anfragen", "Prototypenbau & Funktionsprüfung", "Funktionsfähige Prototypen, Dauertests, Druckprüfungen und technische Begleitung zur Zertifizierung."),
            ("06", "Weitere Anfragen", "Schlüsselfertiger Sondermaschinenbau", "Kundenspezifische Fertigungslinien, Prüfstände und Sondermaschinen von der Mechanik bis zur Inbetriebnahme."),
        ],
        "mfg_eye": "Fertigungskompetenz",
        "mfg_h2": "CNC-Zerspanung & Sonderteilfertigung.",
        "mfg_lead": "Nach technischer Zeichnung oder Muster; vom Einzelstück bis zur Kleinserie, vom Rohling bis zur geschliffenen Funktionsfläche.",
        "caps": [
            {"img": "silindir.webp", "alt": "Hydraulikzylinder", "code": "A.01", "title": "Hydraulikzylinder-Fertigung & Überholung", "desc": "Einfach- und doppeltwirkende Hochdruckzylinder nach Sondermaß; gehonte Zylinderrohre, hartverchromte Kolbenstangen und Dichtungsrevision.", "tag": "Industrie & Baumaschinen"},
            {"img": "kam.webp", "alt": "Kundenspezifische Kurvenscheiben", "code": "A.02", "title": "Kundenspezifische Kurvenscheiben", "desc": "Trommelkurven, Schrittgetriebe, Flach- und M-Kurven sowie Rundschalttisch-Mechanismen für Abfüll- und Verpackungslinien.", "tag": "Abfüll- & Verpackungstechnik"},
            {"bp": "brake", "code": "A.03", "title": "Elektromagnetische Bremsen & Kupplungen", "desc": "Federdruckbremsen, strombetätigte Bremsen und Kupplungen sowie Magnetpulver-Bahnspannungsregler für präzise Drehmomentsteuerung.", "tag": "Drehmoment & Sicherheit"},
            {"img": "ekstruder.webp", "alt": "Extruderschnecken und -zylinder", "code": "A.04", "title": "Extruderzylinder & Sonderwellen", "desc": "Verschleißfeste Extruderschnecken, Zylinderbuchsen und Antriebswellen aus Sonderstählen für Kunststoff- und Gummiextrusion.", "tag": "Vergütungs- & Nitrierstähle"},
            {"bp": "shaft", "code": "A.05", "title": "Präzisionsgeschliffene Bolzen, Buchsen & Wellen", "desc": "Induktiv gehärtete Stahlwellen, Schwerlast-Gelenkbolzen und eng tolerierte Lagerbuchsen im hochgenauen Rundschliff.", "tag": "Oberflächengüte"},
            {"bp": "spare", "code": "A.06", "title": "Industrielle Ersatzteilfertigung", "desc": "Serien- und Sonderersatzteile nach Zeichnung oder Muster für Abfüll-, Textil-, Glasbearbeitungs- und Hafenanlagen.", "tag": "Kurze Lieferzeiten"},
        ],
        "park_h3": "Maschinenpark & Messtechnik",
        "park": [
            ("3-Achs-CNC-Bearbeitungszentrum", "Fräsen"),
            ("4-Achs-CNC-Bearbeitungszentrum", "Fräsen"),
            ("CNC-Drehzentrum", "Drehen"),
            ("Rundschleifmaschine", "Präzisionsschliff"),
            ("Optische / KMG-Messtechnik", "Qualitätsprüfung"),
        ],
        "proc_h3": "Unser Ablauf",
        "steps": [
            ("Anfrage", "Senden Sie technische Zeichnung, 3D-Modell oder Musterteil."),
            ("Prüfung", "Unser Engineering prüft die Machbarkeit und erstellt ein Angebot."),
            ("Fertigung", "Bearbeitung und Präzisionsschliff direkt in unserem Werk."),
            ("Kontrolle", "Auslieferung nach vollständiger Maß- und Funktionsprüfung."),
        ],
        "sec_label": "Branchen",
        "sectors": ["Abfülltechnik", "Glasindustrie", "Textilmaschinen", "Hafen & Schwerbau", "Medizintechnik", "Kunststoff & Gummi"],
        "hbot_eye": "Unsere eigene Marke",
        "hbot_h2": "Schaufenster unseres Engineerings: <span>Hyperbarkammern.</span>",
        "hbot_lead": "Entwickelt und automatisiert von Ensoma Tech — mit eigener Druckbehälter-Auslegung, FEM-Prüfung und Embedded-Software — umfasst HBOT Chamber Tech sechs Modelle für Kliniken, Sportzentren und Privatanwender.",
        "hbot_sys": ["CityOS™ — Android-Steuerung", "CityConnect™ — Fernüberwachung", "CityGuard™ — mehrstufige Sicherheit"],
        "hbot_models": [
            ("oslo.webp", "HBOT Oslo Kammer", "OSLO", "1 Person · liegend · 1,3–1,5 ATA", "Horizontale Kammer mit orthopädischer Liege und CitySilent™-Technik (<60 dB)."),
            ("dubai.webp", "HBOT Dubai Kammer", "DUBAI", "1 Person · sitzend · 1,3–1,5 ATA", "Kompakte vertikale Kammer mit Dual-Touchscreens für Zuhause, Praxis und Studio."),
            ("tokyo.webp", "HBOT Tokyo Kammer", "TOKYO", "2 Personen · Doppelsitz · 1,3–1,5 ATA", "Zweisitzer-Kammer mit Panoramafenstern für gemeinsame Anwendungen oder Begleitung."),
            ("tokyo.webp", "HBOT Tokyo Plus Kammer", "TOKYO PLUS", "2–4 Personen · gewerblich · 2,0–3,0 ATA", "Konfigurierbares Hochdruckmodell für Kliniken und professionelle Sportvereine."),
            ("milano.webp", "HBOT Milano Kammer", "MILANO", "4 Personen · VIP-Kubus · 2,0–6,0 ATA", "Großzügige Kubusarchitektur mit gestepptem Lederinterieur und vier Sitzplätzen."),
            ("geneva.webp", "HBOT Geneva Kammer", "GENEVA", "6–12 Personen · Klinikklasse · 3,0–6,0 ATA", "Modulares Mehrplatzsystem mit Tragenzugang und skalierbarer Krankenhauskapazität."),
        ],
        "hbot_foot": "Ausführliche Modellkonfigurationen, Farben und Spezifikationen finden Sie direkt auf der Marken-Website.",
        "hbot_url": "https://hbotchambertech.com/de/",
        "cnt_eye": "Kontakt",
        "cnt_h2": "Sprechen wir über Ihr Bauteil.",
        "cnt_lead": "Senden Sie uns Ihre Zeichnung, Ihr 3D-Modell oder ein Foto des Musterteils; unser Engineering-Team meldet sich kurzfristig.",
        "cnt_labels": ["Adresse", "Telefon", "WhatsApp", "E-Mail", "Marke"],
        "address_html": "Aydıntepe Mah. Hudut Sok. No:1/4<br>Tuzla / Istanbul, Türkei",
        "wa_cta": "Per WhatsApp schreiben",
        "wa_text": "Hallo, ich schreibe über die Website von Ensoma Tech.",
        "form_h3": "Projekt- & Angebotsanfrage",
        "form_note": "Ihre Anfrage geht direkt an unser Engineering-Team. Technische Zeichnungen können Sie anschließend per E-Mail oder WhatsApp senden.",
        "hp_label": "Ihre Website",
        "f_name": "Vor- und Nachname *",
        "f_name_ph": "Name",
        "f_comp": "Unternehmen",
        "f_comp_ph": "Firmenname",
        "f_email": "E-Mail *",
        "f_email_ph": "name@unternehmen.de",
        "f_tel": "Telefon",
        "f_tel_ph": "+49 ...",
        "f_topic": "Bereich",
        "topics": [
            "Engineering & 3D-Konstruktion",
            "Präzisions-CNC-Fertigung",
            "Hydraulikzylinder Bau / Revision",
            "Kurvenscheiben & Antriebsteile",
            "Weitere Anfragen",
        ],
        "f_msg": "Projektdetails *",
        "f_msg_ph": "Bauteil, Werkstoff, Stückzahl, Toleranzen und gewünschter Liefertermin…",
        "f_btn": "Anfrage senden",
        "f_sending": "Wird gesendet…",
        "f_sent": "Ihre Anfrage ist eingegangen. Unser Engineering-Team prüft sie und meldet sich in Kürze.",
        "f_mail_subj": "Angebotsanfrage — ",
        "f_mail_labels": ["Name", "Unternehmen", "E-Mail", "Telefon", "Bereich"],
        "f_mail_fb": "Ein E-Mail-Entwurf wurde vorbereitet. Falls sich Ihr Programm nicht öffnet, schreiben Sie direkt an info@ensomatech.com.",
        "ftr_desc": "Ihr integrierter Industriepartner für Maschinenbau, Präzisions-CNC-Fertigung und Sondermaschinen.",
        "ftr_h_menu": "Menü",
        "ftr_h_items": "Fertigung",
        "ftr_items": ["CNC-Fräsen & -Drehen", "Hydraulikzylinder", "Kurvenscheiben", "Elektromagnetbremsen", "Extruderzylinder & -schnecken", "Rundschleifen"],
        "ftr_h_cnt": "Kontakt",
        "ftr_copy": "© 2026 Ensoma Tech Engineering & Machinery. Alle Rechte vorbehalten.",
    },
    "ru": {
        "title": "Ensoma Tech | Инжиниринг, ПО и прецизионная ЧПУ-обработка — Стамбул",
        "desc": "Ensoma Tech объединяет 3D CAD/CAM-проектирование, реверс-инжиниринг, МКЭ-анализ, программную автоматизацию и высокоточную ЧПУ-мехобработку под одной крышей в Тузле, Стамбул.",
        "og_title": "Ensoma Tech — От чертежа до готовой детали под одной крышей",
        "og_desc": "Инжиниринг, автоматизация и прецизионная ЧПУ-обработка: гидроцилиндры, кулачковые механизмы, шнеки экструдеров и промышленные запчасти.",
        "ld_desc": "Механическое проектирование, реверс-инжиниринг, ПО автоматизации и прецизионная ЧПУ-обработка.",
        "ld_country": "TR",
        "skip": "Перейти к содержанию",
        "home_aria": "Ensoma Tech главная",
        "menu_aria": "Меню",
        "nav_aria": "Основное меню",
        "lang_aria": "Выбор языка",
        "nav": ["О компании", "Инжиниринг", "Мехобработка", "HBOT Chamber Tech", "Запросить КП"],
        "hero_h1": 'От чертежа до детали, <em>под одной</em> крышей<span class="o">.</span>',
        "hero_lead": "Ensoma Tech объединяет механическое проектирование, инженерные расчёты и реверс-инжиниринг с современным парком ЧПУ. Мы создаём промышленное оборудование и прецизионные узлы собственными силами — от эскиза до сборки.",
        "cta_primary": "Отправить чертёж",
        "cta_secondary": "Производство",
        "svg_stroke": "ХОД 146",
        "svg_chromed": "Ra 0,2 · ТВЁРДЫЙ ХРОМ",
        "svg_honed": "ХОНИНГОВАННАЯ ГИЛЬЗА",
        "svg_cyl": "ГИДРОЦИЛИНДР",
        "svg_sec": "СЕЧЕНИЕ A–A",
        "svg_scale": "МАСШТАБ 1:2",
        "svg_rep": "ТИПОВОЙ ЧЕРТЁЖ",
        "strip": [
            ("Опыт", "35+ лет", "в прецизионной металлообработке"),
            ("Станки", "3 и 4 оси ЧПУ", "обрабатывающие центры, токарка, шлифовка"),
            ("Структура", "Один центр", "проект, ПО и производство"),
            ("Локация", "Тузла, Стамбул", "промзона Айдынтепе"),
        ],
        "disc_eye": "Направления",
        "disc_h2": "Три дисциплины, единая ответственность.",
        "disc_lead": "Конструкторы, программисты и станочники работают в одном контуре. Детали не теряют точность при передаче между подрядчиками.",
        "disc": [
            ("01 — ENGINEERING", "Инжиниринг", "3D CAD/CAM-проектирование, прочностной расчёт МКЭ (FEA), реверс-инжиниринг и НИОКР.", ["SolidWorks", "FEA / МКЭ", "КИМ / оптический контроль"]),
            ("02 — SOFTWARE", "ПО и автоматизация", "Собственная разработка логики ПЛК, панелей HMI, плат IoT-телеметрии и управляющего ПО на Android.", ["PLC / ПЛК", "HMI", "IoT", "Android"]),
            ("03 — MACHINERY", "Производство", "3- и 4-осевые фрезерные ЧПУ-центры, токарные станки с ЧПУ и круглое шлифование деталей.", ["Фрезеровка ЧПУ", "Токарка ЧПУ", "Шлифование"]),
        ],
        "about_alt": "Производственный цех Ensoma Tech",
        "about_cap": "ПРОИЗВОДСТВЕННЫЙ ЦЕХ",
        "about_eye": "О компании",
        "about_h2": "Цех, закалённый опытом и ускоренный технологиями.",
        "about_p1": "Ensoma Tech — технологическое предприятие, выполняющее высокоточную мехобработку, проектирование и автоматизацию оборудования.",
        "about_p2": "Опираясь на более чем 35-летний производственный опыт, мы самостоятельно изготавливаем ответственные узлы машин, гидроцилиндры и приводные механизмы.",
        "about_facts": [
            ("Собственный инжиниринг", "Проектирование, автоматизация, софт и мехобработка сосредоточены под одной крышей."),
            ("Качество", "Стандарт ISO 9001:2015; входной, размерный и функциональный контроль до отгрузки."),
            ("Собственный бренд", 'Гипербарические барокамеры: <a href="#markamiz-hbot" style="border-bottom:1px solid currentColor">HBOT Chamber Tech</a>.'),
        ],
        "eng_eye": "Инжиниринг и НИОКР",
        "eng_h2": "От идеи до работающей машины.",
        "eng_lead": "Достаточно технической задачи, образца или повреждённой детали — остальное мы спроектируем, рассчитаем, испытаем и изготовим.",
        "eng_rows": [
            ("01", "Инжиниринг и 3D-проектирование", "Механическое проектирование и 3D CAD/CAM", "Разработка рабочих 3D-моделей и КД для станин, нестандартных приводов и аппаратов под давлением."),
            ("02", "Инжиниринг и 3D-проектирование", "Реверс-инжиниринг", "Оптические и КИМ-измерения дефицитных или изношенных импортных деталей с переводом в серийную КД."),
            ("03", "Инжиниринг и 3D-проектирование", "Расчёты прочности и давления (FEA)", "Моделирование напряжений, деформаций и усталостного ресурса цилиндров, камер и силовых рам."),
            ("04", "Прочие запросы", "Встраиваемое ПО и автоматизация", "Разработка программ ПЛК, сенсорных HMI-панелей, IoT-модулей и систем управления на Android."),
            ("05", "Прочие запросы", "Прототипирование и испытания", "Создание действующих прототипов, циклические и гидравлические испытания, подготовка к сертификации."),
            ("06", "Прочие запросы", "Изготовление машин под ключ", "Нестандартные линии, испытательные стенды и промышленные машины от механики до пусконаладки."),
        ],
        "mfg_eye": "Производство",
        "mfg_h2": "ЧПУ-обработка и спецдетали.",
        "mfg_lead": "По чертежу или образцу — от единичных деталей до серий, от заготовки до чистового шлифования.",
        "caps": [
            {"img": "silindir.webp", "alt": "Гидроцилиндр", "code": "A.01", "title": "Производство и ремонт гидроцилиндров", "desc": "Цилиндры одно- и двустороннего действия высокого давления: хонингованные гильзы, хромированные штоки и замена уплотнений.", "tag": "Спецтехника и станки"},
            {"img": "kam.webp", "alt": "Специальные кулачки", "code": "A.02", "title": "Специальные кулачки", "desc": "Барабанные, плоские, радиальные и M-кулачки, а также поворотные индексные механизмы для линий розлива и упаковки.", "tag": "Розлив и упаковка"},
            {"bp": "brake", "code": "A.03", "title": "Электромагнитные тормоза и муфты", "desc": "Пружинные и токовые тормоза, электромагнитные муфты и порошковые системы натяжения для точной передачи крутящего момента.", "tag": "Момент и безопасность"},
            {"img": "ekstruder.webp", "alt": "Шнеки и цилиндры экструдеров", "code": "A.04", "title": "Цилиндры экструдеров и спецвалы", "desc": "Износостойкие шнеки, гильзы экструдеров и приводные валы из легированных сталей для переработки полимеров и резины.", "tag": "Легированные стали"},
            {"bp": "shaft", "code": "A.05", "title": "Шлифованные пальцы, втулки и валы", "desc": "Валы с ТВЧ-закалкой, высоконагруженные шарнирные пальцы и прецизионные втулки с круглой шлифовкой в жёстких допусках.", "tag": "Чистота поверхности"},
            {"bp": "spare", "code": "A.06", "title": "Промышленные запасные части", "desc": "Серийные и единичные запчасти по чертежам и образцам для линий розлива, текстиля, стекольной и портовой техники.", "tag": "Оперативная поставка"},
        ],
        "park_h3": "Станочный парк и метрология",
        "park": [
            ("3-осевой фрезерный центр ЧПУ", "Фрезерование"),
            ("4-осевой фрезерный центр ЧПУ", "Фрезерование"),
            ("Токарный центр ЧПУ", "Точение"),
            ("Круглошлифовальный станок", "Шлифование"),
            ("Оптический / КИМ контроль", "Контроль качества"),
        ],
        "proc_h3": "Порядок работы",
        "steps": [
            ("Запрос", "Пришлите чертёж, 3D-модель или образец детали."),
            ("Анализ", "Инженеры оценят технологичность и подготовят расчёт."),
            ("Изготовление", "Обработка и шлифование выполняются в нашем цеху."),
            ("Контроль", "Отгрузка после проверки геометрии и работоспособности."),
        ],
        "sec_label": "Отрасли",
        "sectors": ["Розлив", "Стекло", "Текстиль", "Порты", "Медицина", "Пластики и резина"],
        "hbot_eye": "Наш собственный бренд",
        "hbot_h2": "Витрина нашего инжиниринга: <span>барокамеры HBOT.</span>",
        "hbot_lead": "Созданные и автоматизированные Ensoma Tech (расчёт прочности, давление, встроенное ПО), камеры HBOT Chamber Tech включают шесть моделей для клиник, спортивных центров и частного использования.",
        "hbot_sys": ["CityOS™ — интерфейс Android", "CityConnect™ — телеметрия", "CityGuard™ — многоуровневая защита"],
        "hbot_models": [
            ("oslo.webp", "Барокамера HBOT Oslo", "OSLO", "1 место · лежачая · 1,3–1,5 ATA", "Тихая горизонтальная камера CitySilent™ (<60 дБ) с ортопедическим матрасом."),
            ("dubai.webp", "Барокамера HBOT Dubai", "DUBAI", "1 место · сидячая · 1,3–1,5 ATA", "Компактная вертикальная модель с двумя сенсорными экранами для клиник и дома."),
            ("tokyo.webp", "Барокамера HBOT Tokyo", "TOKYO", "2 места · два кресла · 1,3–1,5 ATA", "Панорамная двухместная камера для совместных сеансов или сопровождения."),
            ("tokyo.webp", "Барокамера HBOT Tokyo Plus", "TOKYO PLUS", "2–4 места · коммерческая · 2,0–3,0 ATA", "Настраиваемая модель повышенного давления для клиник и спортклубов."),
            ("milano.webp", "Барокамера HBOT Milano", "MILANO", "4 места · VIP-куб · 2,0–6,0 ATA", "Просторная куб-камера с кожаной отделкой и комфортом на 4 персоны."),
            ("geneva.webp", "Барокамера HBOT Geneva", "GENEVA", "6–12 мест · госпитальная · 3,0–6,0 ATA", "Модульная многоместная система с заездом каталки для медучреждений."),
        ],
        "hbot_foot": "Конфигурации моделей, цвета и технические характеристики представлены на сайте бренда.",
        "hbot_url": "https://hbotchambertech.com/ru/",
        "cnt_eye": "Контакты",
        "cnt_h2": "Обсудим вашу деталь.",
        "cnt_lead": "Отправьте чертёж, 3D-модель или фото образца — наши инженеры изучат задачу и свяжутся с вами.",
        "cnt_labels": ["Адрес", "Телефон", "WhatsApp", "E-mail", "Бренд"],
        "address_html": "Aydıntepe Mah. Hudut Sok. No:1/4<br>Тузла / Стамбул, Турция",
        "wa_cta": "Написать в WhatsApp",
        "wa_text": "Здравствуйте, пишу с сайта Ensoma Tech.",
        "form_h3": "Запрос проекта и расчёта",
        "form_note": "Заявка поступает напрямую в наш инженерный отдел. Чертежи и файлы можно приложить в ответном письме или в WhatsApp.",
        "hp_label": "Ваш сайт",
        "f_name": "Имя и фамилия *",
        "f_name_ph": "Имя Фамилия",
        "f_comp": "Компания",
        "f_comp_ph": "Название компании",
        "f_email": "E-mail *",
        "f_email_ph": "name@company.com",
        "f_tel": "Телефон",
        "f_tel_ph": "+7 ...",
        "f_topic": "Направление",
        "topics": [
            "Инжиниринг и 3D-проектирование",
            "Прецизионная ЧПУ-обработка",
            "Гидроцилиндры: выпуск / ремонт",
            "Спецкулачки и приводные узлы",
            "Прочие запросы",
        ],
        "f_msg": "Детали запроса *",
        "f_msg_ph": "Описание детали, материал, партия, допуски и желаемый срок…",
        "f_btn": "Отправить запрос",
        "f_sending": "Отправка…",
        "f_sent": "Ваш запрос получен. Инженерный отдел рассмотрит его и ответит в ближайшее время.",
        "f_mail_subj": "Запрос КП — ",
        "f_mail_labels": ["Имя", "Компания", "E-mail", "Телефон", "Направление"],
        "f_mail_fb": "Письмо подготовлено в почтовом клиенте. Если окно не открылось, напишите напрямую на info@ensomatech.com.",
        "ftr_desc": "Ваш промышленный партнёр в области инжиниринга, прецизионной ЧПУ-обработки и нестандартного машиностроения.",
        "ftr_h_menu": "Меню",
        "ftr_h_items": "Производство",
        "ftr_items": ["ЧПУ фрезеровка и токарка", "Гидроцилиндры", "Спецкулачки", "Электромагнитные тормоза", "Шнеки и гильзы экструдеров", "Круглое шлифование"],
        "ftr_h_cnt": "Контакты",
        "ftr_copy": "© 2026 Ensoma Tech Engineering & Machinery. Все права защищены.",
    },
    "ar": {
        "title": "Ensoma Tech | الهندسة الميكانيكية والبرمجيات والتشغيل الدقيق CNC — إسطنبول",
        "desc": "تجمع Ensoma Tech بين التصميم الميكانيكي ثلاثي الأبعاد والهندسة العكسية وتحليل العناصر المحدودة والأتمتة والتشغيل الدقيق CNC تحت سقف واحد في توزلا، إسطنبول.",
        "og_title": "Ensoma Tech — من التصميم إلى التشغيل الدقيق تحت سقف واحد",
        "og_desc": "هندسة ميكانيكية وبرمجيات أتمتة وتشغيل دقيق CNC: أسطوانات هيدروليكية، حدبات مخصصة، أسطوانات بثق وقطع غيار صناعية.",
        "ld_desc": "التصميم الميكانيكي، الهندسة العكسية، برمجيات الأتمتة والتشغيل الدقيق CNC.",
        "ld_country": "TR",
        "skip": "تخطي إلى المحتوى",
        "home_aria": "الصفحة الرئيسية لـ Ensoma Tech",
        "menu_aria": "القائمة",
        "nav_aria": "القائمة الرئيسية",
        "lang_aria": "اختيار اللغة",
        "nav": ["عن الشركة", "الهندسة", "التشغيل CNC", "HBOT Chamber Tech", "اطلب عرض سعر"],
        "hero_h1": 'من التصميم إلى التشغيل، <em>تحت سقف</em> واحد<span class="o">.</span>',
        "hero_lead": "تجمع Ensoma Tech بين التصميم الميكانيكي والمحاكاة والهندسة العكسية والبنية الحديثة للتشغيل بالتحكم الرقمي CNC، لتصنيع الآلات الصناعية والمكونات عالية الدقة داخلياً من الرسم وحتى التجميع.",
        "cta_primary": "أرسل الرسم الهندسي",
        "cta_secondary": "قدرات التصنيع",
        "svg_stroke": "STROKE 146",
        "svg_chromed": "Ra 0.2 · HARD CHROME",
        "svg_honed": "HONED TUBE",
        "svg_cyl": "HYDRAULIC CYLINDER",
        "svg_sec": "SECTION A–A",
        "svg_scale": "SCALE 1:2",
        "svg_rep": "ENGINEERING VIEW",
        "strip": [
            ("الخبرة", "+35 عاماً", "خبرة في التشغيل الآلي الدقيق"),
            ("الماكينات", "CNC 3 و4 محاور", "مراكز تشغيل، خراطة وتجليخ"),
            ("الهيكل", "سقف واحد", "تصميم وبرمجيات وتصنيع"),
            ("الموقع", "توزلا، إسطنبول", "منطقة أيدين تبه الصناعية"),
        ],
        "disc_eye": "ماذا نقدم",
        "disc_h2": "ثلاثة تخصصات، مسؤولية واحدة.",
        "disc_lead": "الفريق الذي يصمم ويبرمج ويصنّع يعمل تحت سقف واحد، فلا تفقد القطع دقتها أثناء التنقل بين ورش منفصلة.",
        "disc": [
            ("01 — ENGINEERING", "الهندسة الميكانيكية", "التصميم الميكانيكي CAD/CAM ثلاثي الأبعاد، تحليل العناصر المحدودة (FEA)، والهندسة العكسية.", ["SolidWorks", "FEA", "قياس بصري / CMM"]),
            ("02 — SOFTWARE", "البرمجيات والأتمتة", "تطوير أنظمة PLC وشاشات HMI وبطاقات القياس عن بعد IoT وبرمجيات التحكم بنظام Android داخلياً.", ["PLC", "HMI", "IoT", "Android"]),
            ("03 — MACHINERY", "التصنيع الدقيق", "مراكز تفريز CNC بـ 3 و4 محاور، خراطة CNC، وتجليخ أسطواني للأسطوانات الهيدروليكية والقطع الدقيقة.", ["تفريز CNC", "خراطة CNC", "تجليخ"]),
        ],
        "about_alt": "ورشة التصنيع في Ensoma Tech",
        "about_cap": "ورشة التصنيع",
        "about_eye": "عن الشركة",
        "about_h2": "ورشة تصنيع تصقلها الخبرة وتسرّعها التكنولوجيا.",
        "about_p1": "Ensoma Tech مؤسسة هندسية وصناعية تقدم خدمات التشغيل الآلي عالي الدقة والتصميم الميكانيكي والأتمتة الصناعية.",
        "about_p2": "استناداً إلى خبرة صناعية تتجاوز 35 عاماً، نصنّع داخلياً قطع الماكينات الحرجة والأسطوانات الهيدروليكية وأنظمة نقل الحركة الخاصة وفق أعلى معايير الدقة.",
        "about_facts": [
            ("هندسة متكاملة", "تُنفذ عمليات التصميم والأتمتة والبرمجة والتشغيل الآلي تحت سقف واحد."),
            ("الجودة", "نظام الجودة ISO 9001:2015؛ فحص الأبعاد والأداء من استلام الخامات حتى التجميع النهائي."),
            ("علامة مسجلة", 'غرف الأكسجين عالي الضغط: <a href="#markamiz-hbot" style="border-bottom:1px solid currentColor">HBOT Chamber Tech</a>.'),
        ],
        "eng_eye": "الهندسة والبحث والتطوير",
        "eng_h2": "من الفكرة إلى آلة عاملة.",
        "eng_lead": "قد لا يتوفر لديك سوى احتياج هندسي أو عينة مستهلكة أو قطعة متضررة؛ ونحن نتولى التصميم والحساب والاختبار والتصنيع.",
        "eng_rows": [
            ("01", "الهندسة والتصميم ثلاثي الأبعاد", "التصميم الميكانيكي و3D CAD/CAM", "تصميم ثلاثي الأبعاد ورسومات تنفيذية جاهزة للتصنيع لهياكل الماكينات وآليات الحركة وأنظمة الضغط."),
            ("02", "الهندسة والتصميم ثلاثي الأبعاد", "الهندسة العكسية", "تحويل القطع المستوردة النادرة أو التالفة إلى نماذج تصنيع دقيقة عبر القياس البصري وأجهزة CMM."),
            ("03", "الهندسة والتصميم ثلاثي الأبعاد", "تحليل المتانة والضغط (FEA)", "محاكاة الإجهاد والتشوه وعمر الكلال للأسطوانات عالية الضغط والغرف والهياكل الديناميكية."),
            ("04", "طلبات أخرى", "البرمجيات المدمجة والأتمتة", "تطوير برمجيات PLC وشاشات اللمس HMI ولوحات IoT وواجهات التحكم المعتمدة على Android."),
            ("05", "طلبات أخرى", "النماذج الأولية والاختبارات الوظيفية", "تصنيع نماذج أولية عاملة وإجراء اختبارات التحمل والضغط والتحضير لمتطلبات الاعتماد."),
            ("06", "طلبات أخرى", "تصنيع الماكينات تسليم مفتاح", "خطوط إنتاج ومنصات اختبار وماكينات صناعية مخصصة من التصنيع الميكانيكي حتى التشغيل الميداني."),
        ],
        "mfg_eye": "قدرات التصنيع",
        "mfg_h2": "التشغيل بالـ CNC وإنتاج القطع الخاصة.",
        "mfg_lead": "وفق الرسم الهندسي أو العينة؛ من القطعة الواحدة إلى الإنتاج المتسلسل، ومن المعدن الخام حتى السطح المجلوخ.",
        "caps": [
            {"img": "silindir.webp", "alt": "أسطوانة هيدروليكية", "code": "A.01", "title": "تصنيع وصيانة الأسطوانات الهيدروليكية", "desc": "أسطوانات ضغط عالٍ أحادية وثنائية الفعل بمقاسات وأشواط خاصة؛ مواسير مصقولة، أعمدة مطلية بالكروم وتجديد موانع التسرب.", "tag": "المعدات الثقيلة والصناعة"},
            {"img": "kam.webp", "alt": "حدبات صناعية مخصصة", "code": "A.02", "title": "حدبات مخصصة (Custom Cams)", "desc": "حدبات أسطوانية ودائرية وحدبات M وآليات فهرسة دورانية لخطوط التعبئة والتغليف والتجميع الآلي.", "tag": "التعبئة والتغليف"},
            {"bp": "brake", "code": "A.03", "title": "الفرامل والقوابض الكهرومغناطيسية", "desc": "فرامل بنوابض وفرامل وقوابض بالتيار الكهربائي وأنظمة شد بالمسحوق المغناطيسي لنقل العزم والتوقف الآمن.", "tag": "العزم والأمان"},
            {"img": "ekstruder.webp", "alt": "حلزون وأسطوانة بثق", "code": "A.04", "title": "أسطوانات البثق والأعمدة الخاصة", "desc": "حلزونات وأسطوانات بثق وأعمدة دفع مقاومة للتآكل من سبائك فولاذية لخطوط بثق البلاستيك والمطاط.", "tag": "سبائك الفولاذ المقسى"},
            {"bp": "shaft", "code": "A.05", "title": "مسامير وجلب وأعمدة مجلوخة بدقة", "desc": "أعمدة مقساة بالحث ومسامير مفصلية للأحمال الثقيلة وجلب بتفاوتات دقيقة عبر التجليخ الأسطواني.", "tag": "جودة السطح"},
            {"bp": "spare", "code": "A.06", "title": "تصنيع قطع الغيار الصناعية", "desc": "قطع غيار متسلسلة ومخصصة لخطوط التعبئة والنسيج والزجاج ومعدات الموانئ وفق الرسم أو العينة.", "tag": "تسليم سريع"},
        ],
        "park_h3": "البنية التحتية للماكينات والقياس",
        "park": [
            ("مركز تشغيل CNC 3 محاور", "تفريز"),
            ("مركز تشغيل CNC 4 محاور", "تفريز"),
            ("مخرطة CNC", "خراطة"),
            ("ماكينة تجليخ أسطواني", "تجليخ دقيق"),
            ("قياس بصري / CMM", "ضبط الجودة"),
        ],
        "proc_h3": "آلية العمل",
        "steps": [
            ("الطلب", "أرسل الرسم الهندسي أو النموذج ثلاثي الأبعاد أو العينة."),
            ("الدراسة", "يقوم فريقنا الهندسي بتقييم قابلية التصنيع وتقديم العرض."),
            ("التصنيع", "تُشغَّل القطع وتُجلَخ على ماكيناتنا داخل المصنع."),
            ("الفحص", "تُسلم بعد اجتياز الفحص البُعدي والوظيفي الكامل."),
        ],
        "sec_label": "القطاعات المخدومة",
        "sectors": ["التعبئة", "الزجاج", "النسيج", "الموانئ", "المعدات الطبية", "البلاستيك والمطاط"],
        "hbot_eye": "علامتنا المسجلة",
        "hbot_h2": "واجهة هندستنا: <span>غرف الأكسجين عالي الضغط.</span>",
        "hbot_lead": "تم تطويرها وأتمتتها بالكامل لدى Ensoma Tech عبر حسابات الضغط وتحليل FEA والبرمجيات المدمجة؛ وتضم علامة HBOT Chamber Tech ستة طرازات للعيادات ومراكز الاستشفاء الرياضي والمنازل.",
        "hbot_sys": ["CityOS™ — واجهة Android", "CityConnect™ — مراقبة عن بعد", "CityGuard™ — أمان متعدد المراحل"],
        "hbot_models": [
            ("oslo.webp", "غرفة HBOT Oslo", "OSLO", "شخص واحد · أفقية · 1.3–1.5 ATA", "غرفة أفقية هادئة بتقنية CitySilent™ (<60 dB) مع مرتبة طبية مريحة."),
            ("dubai.webp", "غرفة HBOT Dubai", "DUBAI", "شخص واحد · جلوس · 1.3–1.5 ATA", "غرفة عمودية مدمجة بشاشتي لمس مزدوجتين للمنازل والعيادات والمكاتب."),
            ("tokyo.webp", "غرفة HBOT Tokyo", "TOKYO", "شخصان · مقعد مزدوج · 1.3–1.5 ATA", "غرفة بمقعدين ونوافذ بانورامية للجلسات المشتركة أو مرافقة المريض."),
            ("tokyo.webp", "غرفة HBOT Tokyo Plus", "TOKYO PLUS", "2–4 أشخاص · احترافية · 2.0–3.0 ATA", "طراز قابل للتخصيص بضغط أعلى مصمم للعيادات والأندية الرياضية."),
            ("milano.webp", "غرفة HBOT Milano", "MILANO", "4 أشخاص · مكعب VIP · 2.0–6.0 ATA", "تصميم مكعب واسع بداخلية جلدية فاخرة وإضاءة LED لراحة أربعة أشخاص."),
            ("geneva.webp", "غرفة HBOT Geneva", "GENEVA", "6–12 شخصاً · فئة المستشفيات · 3.0–6.0 ATA", "نظام معياري متعدد المقاعد يتيح دخول النقالات للمستشفيات والمراكز الطبية."),
        ],
        "hbot_foot": "لخيارات التخصيص والألوان والمواصفات الفنية الكاملة يرجى زيارة الموقع الرسمي للعلامة.",
        "hbot_url": "https://hbotchambertech.com/ar/",
        "cnt_eye": "التواصل",
        "cnt_h2": "دعنا نناقش قطعتك.",
        "cnt_lead": "أرسل الرسم الهندسي أو الملف ثلاثي الأبعاد أو صورة العينة؛ وسيقوم فريقنا الهندسي بالمراجعة والرد عليك.",
        "cnt_labels": ["العنوان", "الهاتف", "واتساب", "البريد الإلكتروني", "العلامة التجارية"],
        "address_html": "Aydıntepe Mah. Hudut Sok. No:1/4<br>توزلا / إسطنبول، تركيا",
        "wa_cta": "راسلنا عبر واتساب",
        "wa_text": "مرحباً، أراسلكم عبر موقع Ensoma Tech.",
        "form_h3": "طلب مشروع وعرض سعر",
        "form_note": "يصل طلبك مباشرة إلى فريقنا الهندسي. يمكنك إرفاق الرسومات والملفات عبر البريد أو واتساب عند تواصلنا معك.",
        "hp_label": "موقعك الإلكتروني",
        "f_name": "الاسم الكامل *",
        "f_name_ph": "الاسم الكامل",
        "f_comp": "الشركة",
        "f_comp_ph": "اسم الشركة",
        "f_email": "البريد الإلكتروني *",
        "f_email_ph": "name@company.com",
        "f_tel": "الهاتف",
        "f_tel_ph": "+966 / +971 ...",
        "f_topic": "مجال الاهتمام",
        "topics": [
            "الهندسة والتصميم ثلاثي الأبعاد",
            "التشغيل الدقيق CNC",
            "تصنيع وصيانة الأسطوانات الهيدروليكية",
            "الحدبات المخصصة وأجزاء الحركة",
            "طلبات أخرى",
        ],
        "f_msg": "تفاصيل الطلب *",
        "f_msg_ph": "وصف القطعة، الخامة، الكمية، التفاوتات وموعد التسليم المطلوب…",
        "f_btn": "إرسال الطلب",
        "f_sending": "جارٍ الإرسال…",
        "f_sent": "تم استلام طلبك بنجاح. سيقوم فريقنا الهندسي بمراجعته والتواصل معك قريباً.",
        "f_mail_subj": "طلب عرض سعر — ",
        "f_mail_labels": ["الاسم", "الشركة", "البريد الإلكتروني", "الهاتف", "المجال"],
        "f_mail_fb": "تم تجهيز مسودة رسالة في تطبيق البريد لديك. إن لم تُفتح تلقائياً، أرسل طلبك مباشرة إلى info@ensomatech.com.",
        "ftr_desc": "شريكك الصناعي المتكامل في الهندسة الميكانيكية والتشغيل الدقيق CNC وحلول الماكينات الصناعية.",
        "ftr_h_menu": "القائمة",
        "ftr_h_items": "بنود التصنيع",
        "ftr_items": ["تفريز وخراطة CNC", "أسطوانات هيدروليكية", "حدبات مخصصة", "فرامل كهرومغناطيسية", "أسطوانات وحلزونات البثق", "تجليخ أسطواني"],
        "ftr_h_cnt": "التواصل",
        "ftr_copy": "© 2026 Ensoma Tech Engineering & Machinery. جميع الحقوق محفوظة.",
    },
}


def render_page(lang: str) -> str:
    c = CONTENT[lang]
    m = LANG_META[lang]
    prefix = "" if lang == "tr" else "../"
    canonical = f"{BASE_URL}/{m['path']}"
    fonts = (
        "https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800"
        "&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600"
    )
    if lang == "ar":
        fonts += "&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700"
    fonts += "&display=swap"

    hreflang_tags = "\n".join(
        f'<link rel="alternate" hreflang="{LANG_META[l]["hreflang"]}" href="{BASE_URL}/{LANG_META[l]["path"]}">'
        for l in LANG_ORDER
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE_URL}/en/">'

    lang_links = []
    for l in LANG_ORDER:
        target = ("./" if l == "tr" else LANG_META[l]["path"]) if lang == "tr" else (
            "../" if l == "tr" else f"../{LANG_META[l]['path']}"
        )
        cur = ' aria-current="page"' if l == lang else ""
        lang_links.append(
            f'<a href="{target}" lang="{l}" hreflang="{l}"{cur}>{LANG_META[l]["code"]}</a>'
        )
    g = GATE[lang]
    sw_href = prefix + SW_PATH[lang]
    gate_html = (
        f'<div class="kapi" id="kapi" role="dialog" aria-modal="true" aria-label="{html.escape(g["aria"])}">'
        f'<div class="kapi-ust"><span class="brand"><img src="{prefix}assets/i/mark.png" alt="" width="190" height="240">'
        f'<span><b>ENSOMA <i>TECH</i></b><small>ENGINEERING • SOFTWARE • MACHINERY</small></span></span>'
        f'<p>{html.escape(g["q"])}</p></div>'
        f'<div class="kapi-iki">'
        f'<a class="kapi-k kapi-yz" href="{sw_href}"><span class="kapi-no">01 · SOFTWARE</span><b>{html.escape(g["sw"])}</b>'
        f'<span class="kapi-d">{html.escape(g["sw_d"])}</span><span class="kapi-git">{html.escape(g["go"])} <svg><use href="#arr"/></svg></span></a>'
        f'<a class="kapi-k kapi-en" href="#ust" id="kapiEn"><span class="kapi-no">02 · ENGINEERING · MACHINERY</span><b>{html.escape(g["ind"])}</b>'
        f'<span class="kapi-d">{html.escape(g["ind_d"])}</span><span class="kapi-git">{html.escape(g["go"])} <svg><use href="#arr"/></svg></span></a>'
        f'</div><div class="kapi-alt">{"".join(lang_links)}</div></div>'
    )

    lang_switcher = f'<div class="lang" role="group" aria-label="{html.escape(c["lang_aria"])}">{"".join(lang_links)}</div>'

    ld_json = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": "Ensoma Tech",
            "url": canonical,
            "logo": f"{BASE_URL}/assets/i/mark.png",
            "slogan": "Engineering • Software • Machinery",
            "description": c["ld_desc"],
            "email": "info@ensomatech.com",
            "telephone": "+905333058672",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Aydıntepe Mah. Hudut Sok. No:1/4",
                "addressLocality": "Tuzla",
                "addressRegion": "İstanbul",
                "addressCountry": c["ld_country"],
            },
            "brand": {"@type": "Brand", "name": "HBOT Chamber Tech", "url": "https://hbotchambertech.com"},
        },
        ensure_ascii=False,
        separators=(",", ":"),
    )

    strip_html = "\n        ".join(
        f"<div><dt>{html.escape(k)}</dt><dd>{html.escape(v)}<small>{html.escape(s)}</small></dd></div>"
        for k, v, s in c["strip"]
    )

    disc_colors = ["var(--blue)", "var(--teal);--d:.1s", "var(--orange);--d:.2s"]
    disc_html = "\n      ".join(
        f'<article class="rv" style="--c:{col}">\n'
        f'        <span class="n">{html.escape(n)}</span>\n'
        f"        <h3>{html.escape(t)}</h3>\n"
        f"        <p>{html.escape(p)}</p>\n"
        f'        <ul>{"".join(f"<li>{html.escape(x)}</li>" for x in tags)}</ul>\n'
        f"      </article>"
        for (n, t, p, tags), col in zip(c["disc"], disc_colors)
    )

    facts_html = "\n        ".join(
        f"<li><b>{html.escape(k)}</b><span>{v}</span></li>"
        if k == c["about_facts"][-1][0]
        else f"<li><b>{html.escape(k)}</b><span>{html.escape(v)}</span></li>"
        for k, v in c["about_facts"]
    )

    row_icons = [
        ('<svg viewBox="0 0 48 48"><path d="M24 5l16 9v20l-16 9-16-9V14z"/><path d="M8 14l16 9 16-9M24 23v20"/></svg>', "var(--blue)"),
        ('<svg viewBox="0 0 48 48"><path d="M38 20a15 15 0 0 0-27-6M10 28a15 15 0 0 0 27 6"/><path d="M11 6v8h8M37 42v-8h-8"/><circle cx="24" cy="24" r="5"/></svg>', "var(--blue)"),
        ('<svg viewBox="0 0 48 48"><path d="M6 40L24 8l18 32z"/><path d="M15 24h18M10.5 32h27M24 8v32M15 24l9 16 9-16" opacity=".6"/></svg>', "var(--blue)"),
        ('<svg viewBox="0 0 48 48"><rect x="12" y="12" width="24" height="24"/><path d="M18 6v6M24 6v6M30 6v6M18 36v6M24 36v6M30 36v6M6 18h6M6 24h6M6 30h6M36 18h6M36 24h6M36 30h6"/><path d="M21 20l-3 4 3 4M27 20l3 4-3 4"/></svg>', "var(--teal)"),
        ('<svg viewBox="0 0 48 48"><path d="M8 34a16 16 0 1 1 32 0"/><path d="M24 34l8-13"/><circle cx="24" cy="34" r="2.5"/><path d="M6 41h36"/></svg>', "var(--teal)"),
        ('<svg viewBox="0 0 48 48"><path d="M6 42V22l12 7v-7l12 7V10h10v32z"/><path d="M12 35h5M21 35h5M30 35h5"/></svg>', "var(--orange)"),
    ]
    rows_html = "\n      ".join(
        f'<a class="row rv" href="#iletisim" data-konu="{html.escape(konu)}" style="--c:{col}">\n'
        f'        <span class="n">{n}</span>\n'
        f'        <span class="ic">{ic}</span>\n'
        f"        <h3>{html.escape(t)}</h3>\n"
        f"        <p>{html.escape(p)}</p>\n"
        f'        <span class="go"><svg><use href="#arr"/></svg></span>\n'
        f"      </a>"
        for (n, konu, t, p), (ic, col) in zip(c["eng_rows"], row_icons)
    )

    bp_svgs = {
        "brake": '<svg viewBox="0 0 220 130"><circle cx="110" cy="65" r="54"/><circle cx="110" cy="65" r="40"/><circle cx="110" cy="65" r="16"/><circle cx="110" cy="65" r="8"/><circle cx="110" cy="18" r="3.5"/><circle cx="150.7" cy="41.5" r="3.5"/><circle cx="150.7" cy="88.5" r="3.5"/><circle cx="110" cy="112" r="3.5"/><circle cx="69.3" cy="88.5" r="3.5"/><circle cx="69.3" cy="41.5" r="3.5"/><path class="c" d="M40 65h140M110 2v126"/><path class="d" d="M110 65l34-20h40"/></svg>',
        "shaft": '<svg viewBox="0 0 220 130"><path d="M24 50h34v-12h62v-10h50v74h-50v-10H58V80H24z"/><path d="M58 38v42M120 28v74"/><path class="c" d="M10 65h200"/><path class="d" d="M58 114h62M58 108v10M120 108v10M190 28v74M184 28h10M184 102h10"/></svg>',
        "spare": '<svg viewBox="0 0 220 130"><path d="M30 30h70v70H30z"/><circle cx="65" cy="65" r="20"/><circle cx="42" cy="42" r="4"/><circle cx="88" cy="42" r="4"/><circle cx="42" cy="88" r="4"/><circle cx="88" cy="88" r="4"/><path d="M130 30h18v24h30v22h-30v24h-18z"/><path class="c" d="M20 65h90M65 20v90M122 65h66"/><path class="d" d="M30 114h70M30 108v10M100 108v10"/></svg>',
    }
    caps_delays = ["", ' style="--d:.08s"', ' style="--d:.16s"', "", ' style="--d:.08s"', ' style="--d:.16s"']
    img_dims = {"silindir.webp": (1100, 614), "kam.webp": (800, 342), "ekstruder.webp": (800, 531)}
    caps_html = []
    for cap, delay in zip(c["caps"], caps_delays):
        if "img" in cap:
            w, h = img_dims[cap["img"]]
            media = f'<div class="m"><img src="{prefix}assets/i/{cap["img"]}" alt="{html.escape(cap["alt"])}" width="{w}" height="{h}" loading="lazy"><span class="k">{cap["code"]}</span></div>'
        else:
            media = f'<div class="m bp">{bp_svgs[cap["bp"]]}<span class="k">{cap["code"]}</span></div>'
        caps_html.append(
            f'<article class="cap rv"{delay}>\n        {media}\n'
            f'        <div class="b"><h3>{html.escape(cap["title"])}</h3><p>{html.escape(cap["desc"])}</p><span class="tag">{html.escape(cap["tag"])}</span></div>\n'
            f"      </article>"
        )

    park_html = "\n          ".join(f"<li>{html.escape(a)} <span>{html.escape(b)}</span></li>" for a, b in c["park"])
    steps_html = "\n          ".join(f"<li><b>{html.escape(a)}</b><p>{html.escape(b)}</p></li>" for a, b in c["steps"])
    sectors_html = "".join(f"<span>{html.escape(s)}</span>" for s in c["sectors"])
    sys_html = "".join(f"<span>{html.escape(s)}</span>" for s in c["hbot_sys"])

    model_dims = {"oslo.webp": (900, 674), "dubai.webp": (900, 600), "tokyo.webp": (900, 600), "milano.webp": (900, 720), "geneva.webp": (900, 600)}
    models_html = []
    for (img, alt, name, spec, desc), delay in zip(c["hbot_models"], caps_delays):
        w, h = model_dims[img]
        models_html.append(
            f'<a class="model rv"{delay} href="{c["hbot_url"]}" target="_blank" rel="noopener">\n'
            f'        <img src="{prefix}assets/i/{img}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy">\n'
            f'        <span class="t"><b>{name}</b><span class="s">{html.escape(spec)}</span><p>{html.escape(desc)}</p></span>\n'
            f"      </a>"
        )

    topics_html = "\n          ".join(f"<option>{html.escape(t)}</option>" for t in c["topics"])
    ftr_items_html = "".join(f"<li>{html.escape(i)}</li>" for i in c["ftr_items"])
    wa_url = f'https://wa.me/905333058672?text={c["wa_text"].replace(" ", "%20")}'
    dir_attr = f' dir="{m["dir"]}"' if m["dir"] == "rtl" else ""

    js_cfg = json.dumps(
        {
            "send": c["f_btn"],
            "sending": c["f_sending"],
            "sent": c["f_sent"],
            "subj": c["f_mail_subj"],
            "labels": c["f_mail_labels"],
            "fb": c["f_mail_fb"],
        },
        ensure_ascii=False,
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}"{dir_attr} class="no-js">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(c["title"])}</title>
<meta name="description" content="{html.escape(c["desc"])}">
<meta name="theme-color" content="#0a121d">
<link rel="canonical" href="{canonical}">
{hreflang_tags}
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE_URL}/assets/i/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:locale" content="{m["og_locale"]}">
<meta property="og:site_name" content="Ensoma Tech">
<meta property="og:title" content="{html.escape(c["og_title"])}">
<meta property="og:description" content="{html.escape(c["og_desc"])}">
<link rel="icon" type="image/png" href="{prefix}assets/i/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/style.css?v={CSS_VER}">
<script>(function(d){{d.classList.remove('no-js');var h=location.hash,s=0;try{{s=sessionStorage.getItem('ens-kapi')}}catch(e){{}}if(h!=='#kapi'&&(s||h.length>1))d.classList.add('kapi-yok');else d.classList.add('kapi-acik')}})(document.documentElement)</script>
<script type="application/ld+json">
{ld_json}
</script>
</head>
<body>
<a class="skip" href="#icerik">{html.escape(c["skip"])}</a>

<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="arr" viewBox="0 0 18 18"><path d="M2 9h13M10 4l5 5-5 5"/></symbol>
</svg>

{gate_html}

<header class="hdr" id="hdr">
  <div class="wrap">
    <a href="#ust" class="brand" aria-label="{html.escape(c["home_aria"])}">
      <img src="{prefix}assets/i/mark.png" alt="" width="190" height="240">
      <span><b>ENSOMA <i>TECH</i></b><small>ENGINEERING • SOFTWARE • MACHINERY</small></span>
    </a>
    <button class="burger" id="burger" aria-label="{html.escape(c["menu_aria"])}" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{html.escape(c["nav_aria"])}">
      <a href="#kurumsal">{html.escape(c["nav"][0])}</a>
      <a href="#muhendislik">{html.escape(c["nav"][1])}</a>
      <a href="#talasli-imalat">{html.escape(c["nav"][2])}</a>
      <a href="#markamiz-hbot">{html.escape(c["nav"][3])}</a>
      <a href="{sw_href}" class="nav-yz">{html.escape(g.get("nav", g["sw"]))}</a>
      <a href="#iletisim" class="btn btn-p">{html.escape(c["nav"][4])}</a>
      {lang_switcher}
    </nav>
  </div>
</header>

<main id="icerik">

<!-- HERO -->
<section class="hero" id="ust">
  <div class="grid-bg"></div>
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <div class="tri" aria-label="Engineering, Software, Machinery">
          <span style="--c:var(--blue)">ENGINEERING</span>
          <span style="--c:var(--teal)">SOFTWARE</span>
          <span style="--c:var(--orange)">MACHINERY</span>
        </div>
        <h1>{c["hero_h1"]}</h1>
        <p class="lead">{html.escape(c["hero_lead"])}</p>
        <div class="cta">
          <a href="#iletisim" class="btn btn-p">{html.escape(c["cta_primary"])} <svg><use href="#arr"/></svg></a>
          <a href="#talasli-imalat" class="btn btn-g">{html.escape(c["cta_secondary"])}</a>
        </div>
      </div>

      <div class="draw" aria-hidden="true">
        <svg viewBox="0 84 640 356">
          <defs>
            <pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#7fa6d8" stroke-width=".8"/></pattern>
            <marker id="ah" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1l7 3-7 3z" fill="#f47b20"/></marker>
          </defs>
          <line class="ctr f" x1="6" y1="210" x2="634" y2="210"/>
          <line class="ctr f" x1="46" y1="172" x2="46" y2="248"/>
          <line class="ctr f" x1="584" y1="170" x2="584" y2="250"/>
          <rect class="ln a" pathLength="1" x="96" y="150" width="328" height="120"/>
          <rect class="f" x="104" y="150" width="312" height="14" fill="url(#hatch)"/>
          <rect class="f" x="104" y="256" width="312" height="14" fill="url(#hatch)"/>
          <line class="thin a a2" pathLength="1" x1="104" y1="164" x2="416" y2="164"/>
          <line class="thin a a2" pathLength="1" x1="104" y1="256" x2="416" y2="256"/>
          <rect class="ln a" pathLength="1" x="70" y="140" width="34" height="140"/>
          <circle class="ln a a2" pathLength="1" cx="46" cy="210" r="24"/>
          <circle class="ln a a3" pathLength="1" cx="46" cy="210" r="10.5"/>
          <rect class="ln a a2" pathLength="1" x="416" y="140" width="34" height="140"/>
          <rect class="ln a a2" pathLength="1" x="232" y="164" width="38" height="92"/>
          <path class="thin a a3" pathLength="1" d="M241 164v92M251 164v92M261 164v92"/>
          <path class="ln a a3" pathLength="1" d="M270 190H560M270 230H560"/>
          <circle class="ln a a3" pathLength="1" cx="584" cy="210" r="25"/>
          <circle class="ln a a3" pathLength="1" cx="584" cy="210" r="11"/>
          <path class="ln a a3" pathLength="1" d="M126 150v-18h20v18M376 150v-18h20v18"/>

          <g class="f f2">
            <path class="dim" d="M46 258V352M584 260V352"/>
            <line class="dim" x1="46" y1="344" x2="584" y2="344" marker-start="url(#ah)" marker-end="url(#ah)"/>
            <text class="o" x="315" y="337" text-anchor="middle">L = 538 ±0,1</text>

            <path class="dim" d="M270 160V96M416 136V96"/>
            <line class="dim" x1="270" y1="104" x2="416" y2="104" marker-start="url(#ah)" marker-end="url(#ah)"/>
            <text class="o" x="343" y="97" text-anchor="middle">{html.escape(c["svg_stroke"])}</text>

            <line class="dim" x1="180" y1="164" x2="180" y2="256" marker-start="url(#ah)" marker-end="url(#ah)"/>
            <text class="o" x="188" y="204">Ø92 H8</text>

            <line class="dim" x1="500" y1="190" x2="500" y2="230" marker-start="url(#ah)" marker-end="url(#ah)"/>
            <path class="dim" d="M500 190V168h18"/>
            <text class="o" x="522" y="171">Ø40 f7</text>

            <path class="thin" d="M330 190l22-46h46"/>
            <text class="t" x="356" y="138">{html.escape(c["svg_chromed"])}</text>
            <path class="thin" d="M150 263l-22 46H96"/>
            <text class="t" x="60" y="324">{html.escape(c["svg_honed"])}</text>
          </g>

          <g class="f f2">
            <rect class="thin" x="416" y="378" width="218" height="54"/>
            <path class="thin" d="M416 396h218M532 396v36"/>
            <text x="424" y="391">ENSOMA TECH</text>
            <text class="m" x="424" y="411">{html.escape(c["svg_cyl"])}</text>
            <text class="m" x="424" y="424">{html.escape(c["svg_sec"])}</text>
            <text class="m" x="540" y="411">{html.escape(c["svg_scale"])}</text>
            <text class="m" x="540" y="424">{html.escape(c["svg_rep"])}</text>
          </g>
        </svg>
      </div>
    </div>
  </div>

  <div class="strip">
    <div class="wrap">
      <dl>
        {strip_html}
      </dl>
    </div>
  </div>
</section>

<!-- DISCIPLINES -->
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <div class="rv">
        <p class="eyebrow">{html.escape(c["disc_eye"])}</p>
        <h2>{html.escape(c["disc_h2"])}</h2>
      </div>
      <p class="lead rv" style="--d:.1s">{html.escape(c["disc_lead"])}</p>
    </div>
    <div class="disc">
      {disc_html}
    </div>
  </div>
</section>

<!-- ABOUT -->
<section class="sec alt" id="kurumsal">
  <div class="wrap about">
    <figure class="photo rv">
      <img src="{prefix}assets/i/atolye.webp" alt="{html.escape(c["about_alt"])}" width="1600" height="1063" loading="lazy">
      <figcaption>{html.escape(c["about_cap"])}</figcaption>
    </figure>
    <div class="rv" style="--d:.1s">
      <p class="eyebrow">{html.escape(c["about_eye"])}</p>
      <h2>{html.escape(c["about_h2"])}</h2>
      <div class="body">
        <p>{html.escape(c["about_p1"])}</p>
        <p>{html.escape(c["about_p2"])}</p>
      </div>
      <ul class="facts">
        {facts_html}
      </ul>
    </div>
  </div>
</section>

<!-- ENGINEERING -->
<section class="sec dark" id="muhendislik">
  <div class="wrap">
    <div class="sec-head">
      <div class="rv">
        <p class="eyebrow">{html.escape(c["eng_eye"])}</p>
        <h2>{html.escape(c["eng_h2"])}</h2>
      </div>
      <p class="lead rv" style="--d:.1s">{html.escape(c["eng_lead"])}</p>
    </div>

    <div class="rows">
      {rows_html}
    </div>
  </div>
</section>

<!-- MANUFACTURING -->
<section class="sec alt" id="talasli-imalat">
  <div class="wrap">
    <div class="sec-head">
      <div class="rv">
        <p class="eyebrow">{html.escape(c["mfg_eye"])}</p>
        <h2>{html.escape(c["mfg_h2"])}</h2>
      </div>
      <p class="lead rv" style="--d:.1s">{html.escape(c["mfg_lead"])}</p>
    </div>

    <div class="caps">
      {"".join(caps_html)}
    </div>

    <div class="park">
      <div class="rv">
        <h3>{html.escape(c["park_h3"])}</h3>
        <ul>
          {park_html}
        </ul>
      </div>
      <div class="rv" style="--d:.1s">
        <h3>{html.escape(c["proc_h3"])}</h3>
        <ol class="steps">
          {steps_html}
        </ol>
      </div>
    </div>

    <div class="sectors rv">
      <b>{html.escape(c["sec_label"])}</b>
      {sectors_html}
    </div>
  </div>
</section>

<!-- HBOT -->
<section class="sec hbot" id="markamiz-hbot">
  <div class="wrap">
    <div class="hbot-top">
      <div class="rv">
        <span class="logo"><img src="{prefix}assets/i/hbot-logo.webp" alt="HBOT Chamber Tech" width="640" height="151" loading="lazy"></span>
        <p class="eyebrow">{html.escape(c["hbot_eye"])}</p>
        <h2>{c["hbot_h2"]}</h2>
      </div>
      <div class="rv" style="--d:.1s">
        <p class="lead">{html.escape(c["hbot_lead"])}</p>
        <div class="sys">{sys_html}</div>
      </div>
    </div>

    <div class="models">
      {"".join(models_html)}
    </div>

    <div class="hbot-foot rv">
      <p>{html.escape(c["hbot_foot"])}</p>
      <a class="btn btn-w" href="{c["hbot_url"]}" target="_blank" rel="noopener">hbotchambertech.com <svg><use href="#arr"/></svg></a>
    </div>
  </div>
</section>

<!-- CONTACT -->
<section class="sec dark" id="iletisim">
  <div class="wrap contact">
    <div class="rv">
      <p class="eyebrow">{html.escape(c["cnt_eye"])}</p>
      <h2>{html.escape(c["cnt_h2"])}</h2>
      <p class="lead">{html.escape(c["cnt_lead"])}</p>
      <ul class="cinfo">
        <li><b>{html.escape(c["cnt_labels"][0])}</b><span>{c["address_html"]}</span></li>
        <li><b>{html.escape(c["cnt_labels"][1])}</b><span><a href="tel:+905333058672">+90 533 305 86 72</a></span></li>
        <li><b>{html.escape(c["cnt_labels"][2])}</b><span><a href="{wa_url}" target="_blank" rel="noopener">{html.escape(c["wa_cta"])}</a></span></li>
        <li><b>{html.escape(c["cnt_labels"][3])}</b><span><a href="mailto:info@ensomatech.com">info@ensomatech.com</a></span></li>
        <li><b>{html.escape(c["cnt_labels"][4])}</b><span><a href="{c["hbot_url"]}" target="_blank" rel="noopener">hbotchambertech.com</a></span></li>
      </ul>
    </div>

    <form id="teklif" class="rv" style="--d:.1s" novalidate>
      <h3>{html.escape(c["form_h3"])}</h3>
      <p class="note" id="formNote">{html.escape(c["form_note"])}</p>
      <div class="hp" aria-hidden="true"><label>{html.escape(c["hp_label"])}<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
      <div class="f2">
        <label><span>{html.escape(c["f_name"])}</span><input name="ad" type="text" required autocomplete="name" placeholder="{html.escape(c["f_name_ph"])}"></label>
        <label><span>{html.escape(c["f_comp"])}</span><input name="firma" type="text" autocomplete="organization" placeholder="{html.escape(c["f_comp_ph"])}"></label>
      </div>
      <div class="f2">
        <label><span>{html.escape(c["f_email"])}</span><input name="eposta" type="email" required autocomplete="email" placeholder="{html.escape(c["f_email_ph"])}"></label>
        <label><span>{html.escape(c["f_tel"])}</span><input name="tel" type="tel" autocomplete="tel" placeholder="{html.escape(c["f_tel_ph"])}"></label>
      </div>
      <label><span>{html.escape(c["f_topic"])}</span>
        <select name="konu" id="konu">
          {topics_html}
        </select>
      </label>
      <label><span>{html.escape(c["f_msg"])}</span><textarea name="mesaj" required placeholder="{html.escape(c["f_msg_ph"])}"></textarea></label>
      <button class="btn btn-p" type="submit"><span id="formBtn">{html.escape(c["f_btn"])}</span> <svg><use href="#arr"/></svg></button>
      <p id="formMsg" role="status" hidden></p>
    </form>
  </div>
</section>

</main>

<footer class="ftr">
  <div class="wrap">
    <div class="ftr-g">
      <div>
        <a href="#ust" class="brand"><img src="{prefix}assets/i/mark.png" alt="" width="190" height="240" loading="lazy"><span><b>ENSOMA <i>TECH</i></b><small>ENGINEERING • SOFTWARE • MACHINERY</small></span></a>
        <p style="max-width:34ch">{html.escape(c["ftr_desc"])}</p>
      </div>
      <div>
        <h4>{html.escape(c["ftr_h_menu"])}</h4>
        <ul><li><a href="#kurumsal">{html.escape(c["nav"][0])}</a></li><li><a href="#muhendislik">{html.escape(c["nav"][1])}</a></li><li><a href="#talasli-imalat">{html.escape(c["nav"][2])}</a></li><li><a href="#markamiz-hbot">{html.escape(c["nav"][3])}</a></li><li><a href="{sw_href}">{html.escape(g["sw"])}</a></li><li><a href="#iletisim">{html.escape(c["nav"][4])}</a></li></ul>
      </div>
      <div>
        <h4>{html.escape(c["ftr_h_items"])}</h4>
        <ul>{ftr_items_html}</ul>
      </div>
      <div>
        <h4>{html.escape(c["ftr_h_cnt"])}</h4>
        <ul><li>{c["address_html"]}</li><li><a href="tel:+905333058672">+90 533 305 86 72</a></li><li><a href="mailto:info@ensomatech.com">info@ensomatech.com</a></li></ul>
      </div>
    </div>
    <div class="ftr-b">
      <span>{html.escape(c["ftr_copy"])}</span>
      <span>ENGINEERING • SOFTWARE • MACHINERY</span>
    </div>
  </div>
</footer>

<a class="wa" href="{wa_url}" target="_blank" rel="noopener" aria-label="{html.escape(c["wa_cta"])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm0 1.67c2.2 0 4.27.86 5.82 2.42a8.2 8.2 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23-1.48 0-2.93-.39-4.19-1.15l-.3-.17-3.12.82.83-3.04-.2-.32a8.19 8.19 0 0 1-1.26-4.38c.01-4.54 3.7-8.24 8.25-8.24ZM8.53 7.33c-.16 0-.43.06-.66.31-.22.25-.87.86-.87 2.07 0 1.22.89 2.39 1 2.56.14.17 1.76 2.67 4.25 3.73.59.27 1.05.42 1.41.53.59.19 1.13.16 1.56.1.48-.07 1.46-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.07-.1-.23-.16-.48-.27-.25-.14-1.47-.74-1.69-.82-.23-.08-.37-.12-.56.12-.16.25-.64.81-.78.97-.15.17-.29.19-.53.07-.26-.13-1.06-.39-2-1.23-.74-.66-1.23-1.47-1.38-1.72-.12-.24-.01-.39.11-.5.11-.11.27-.29.37-.44.13-.14.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.11-.56-1.35-.77-1.84-.2-.48-.4-.42-.56-.43-.14 0-.3-.01-.47-.01Z"/></svg><span>WhatsApp</span></a>
<script>
(function(){{
  var C={js_cfg};
  var kapi=document.getElementById('kapi'),root=document.documentElement;
  document.getElementById('kapiEn').addEventListener('click',function(e){{
    e.preventDefault();try{{sessionStorage.setItem('ens-kapi','1')}}catch(x){{}}
    kapi.classList.add('git');setTimeout(function(){{root.classList.remove('kapi-acik');root.classList.add('kapi-yok')}},420);
    if(location.hash==='#kapi')history.replaceState(null,'',location.pathname);
  }});
  window.addEventListener('pageshow',function(e){{if(e.persisted&&location.hash!=='#kapi'){{var s=0;try{{s=sessionStorage.getItem('ens-kapi')}}catch(x){{}}if(s){{root.classList.remove('kapi-acik');root.classList.add('kapi-yok')}}}}}});

  var hdr=document.getElementById('hdr'),burger=document.getElementById('burger'),nav=document.getElementById('nav');
  function onScroll(){{hdr.classList.toggle('solid',window.scrollY>24)}}
  onScroll();window.addEventListener('scroll',onScroll,{{passive:true}});

  function closeNav(){{nav.classList.remove('open');burger.setAttribute('aria-expanded','false')}}
  burger.addEventListener('click',function(){{var o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o)}});
  nav.addEventListener('click',function(e){{if(e.target.closest('a'))closeNav()}});
  document.addEventListener('keydown',function(e){{if(e.key==='Escape')closeNav()}});

  var rv=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){{
    var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -8% 0px',threshold:.08}});
    rv.forEach(function(el){{io.observe(el)}});
  }}else rv.forEach(function(el){{el.classList.add('in')}});

  var links=[].slice.call(nav.querySelectorAll('a[href^="#"]:not(.btn)'));
  if('IntersectionObserver' in window){{
    var so=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)links.forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)}})}})}},{{rootMargin:'-45% 0px -50% 0px'}});
    links.forEach(function(a){{var s=document.querySelector(a.getAttribute('href'));if(s)so.observe(s)}});
  }}

  document.querySelectorAll('[data-konu]').forEach(function(a){{a.addEventListener('click',function(){{var s=document.getElementById('konu');[].forEach.call(s.options,function(o){{if(o.text===a.dataset.konu)s.value=o.value}})}})}});

  document.querySelectorAll('.caps,.models').forEach(function(sc){{
    var d=document.createElement('div');d.className='dots';d.setAttribute('aria-hidden','true');
    var k=[].slice.call(sc.children),pts=k.map(function(){{var i=document.createElement('i');d.appendChild(i);return i}});
    sc.after(d);
    function upd(){{var m=sc.scrollLeft+sc.clientWidth/2,b=0,bd=1e9;k.forEach(function(el,n){{var x=Math.abs(el.offsetLeft+el.offsetWidth/2-m);if(x<bd){{bd=x;b=n}}}});pts.forEach(function(p,n){{p.classList.toggle('on',n===b)}})}}
    upd();sc.addEventListener('scroll',upd,{{passive:true}});
  }});

  var FORM_UC='{FORM_UC}';
  var form=document.getElementById('teklif'),msg=document.getElementById('formMsg'),t0=Date.now(),busy=false;
  var btn=document.getElementById('formBtn');
  function say(m){{msg.hidden=false;msg.textContent=m}}
  function posta(f){{
    var L=C.labels;
    var body=L[0]+': '+f.ad.value+'\\n'+L[1]+': '+(f.firma.value||'-')+'\\n'+L[2]+': '+f.eposta.value+'\\n'+L[3]+': '+(f.tel.value||'-')+'\\n'+L[4]+': '+f.konu.value+'\\n\\n'+f.mesaj.value;
    window.location.href='mailto:info@ensomatech.com?subject='+encodeURIComponent(C.subj+f.konu.value)+'&body='+encodeURIComponent(body);
    say(C.fb);
  }}
  form.addEventListener('submit',function(e){{
    e.preventDefault();
    if(busy)return;
    if(!form.checkValidity()){{form.reportValidity();return}}
    var f=form.elements;
    if(!FORM_UC){{posta(f);return}}
    busy=true;btn.textContent=C.sending;
    fetch(FORM_UC,{{method:'POST',headers:{{'Content-Type':'text/plain;charset=utf-8'}},body:JSON.stringify({{ad:f.ad.value,firma:f.firma.value,eposta:f.eposta.value,tel:f.tel.value,konu:f.konu.value,mesaj:f.mesaj.value,website:f.website.value,sure:Math.round((Date.now()-t0)/1000),sayfa:location.href}})}})
      .then(function(r){{return r.json()}}).then(function(j){{
        if(!j||!j.ok)throw new Error('ret');
        form.reset();t0=Date.now();say(C.sent);
      }}).catch(function(){{posta(f)}})
      .then(function(){{busy=false;btn.textContent=C.send}});
  }});
}})();
</script>
</body>
</html>
"""


def main() -> None:
    for lang in LANG_ORDER:
        out_dir = ROOT if lang == "tr" else (ROOT / lang)
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_page(lang), encoding="utf-8")

    urls = "\n".join(
        f"  <url><loc>{BASE_URL}/{LANG_META[l]['path']}</loc><lastmod>2026-12-20</lastmod></url>"
        for l in LANG_ORDER
    ) + "\n" + "\n".join(
        f"  <url><loc>{BASE_URL}/{SW_PATH[l]}</loc><lastmod>2026-12-20</lastmod></url>"
        for l in LANG_ORDER
    )
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
    )
    print("Generated:", [str((ROOT if l == "tr" else ROOT / l) / "index.html") for l in LANG_ORDER])


if __name__ == "__main__":
    main()

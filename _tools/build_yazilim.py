#!/usr/bin/env python3
"""Yazılım bölümü sayfalarını (TR, EN, DE, RU, AR) üretir: Opselix, Kervan, Yeni Şehir.
Ana sayfaları ve site haritasını build_i18n.py üretir; önce o, sonra bu çalışır."""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_i18n import BASE_URL, CSS_VER, GATE, LANG_META, LANG_ORDER, ROOT, SW_PATH  # noqa: E402

APP_STORE = "https://apps.apple.com/app/apple-store/id6848342162?pt=129984298&ct=ensoma_web&mt=8"

T = {
    "tr": {
        "title": "Ensoma Tech Yazılım | Opselix, Kervan ve Yeni Şehir",
        "desc": "Ensoma Tech yazılım bölümü: Opselix iş yönetim yazılımı ile Kervan ve Yeni Şehir mobil oyunları.",
        "eyebrow": "Ensoma Tech · Yazılım",
        "h1": "İşi yöneten yazılım, elden bırakılmayan oyun.",
        "lead": "Yazılım bölümümüz üç ürün geliştirir: şirketlerin günlük işini tek ekranda toplayan Opselix ile mobil oyunlarımız Kervan ve Yeni Şehir.",
        "ind": "Endüstri", "contact": "İletişim", "menu": "Menü", "nav": "Yazılım menüsü", "lang": "Dil seçimi", "home": "Giriş ekranı", "skip": "İçeriğe geç",
        "tags": ["İş yazılımı", "Mobil oyun", "Mobil oyun"],
        "rozet": ["App Store'da", "Hazırlanıyor", "Geliştiriliyor"],
        "p": [
            {"sub": "Çok şirketli yapılar için iş yönetim yazılımı",
             "p": "Bugün hangi müşteriye dönmeniz gerekiyor? Opselix ile teklifin sorumlusunu, takip tarihini ve sonraki adımı iPhone’da görün. Örnek verilerle kayıt olmadan deneyin.",
             "f": [("Tek veri omurgası", "CRM'den finansa 24 modül aynı kayıtlar üzerinde çalışır."), ("Çok şirket, tek pano", "Grup şirketleri ayrı tutulur, yönetici hepsini birlikte görür."), ("Web ve iPhone", "Tarayıcıdan ve App Store'daki iPhone uygulamasından kullanılır.")],
             "alt": "Opselix pano ekranı", "b": ["Sektör örneklerini görün", "App Store’dan indirin"]},
            {"sub": "İpek Yolu bulmacası",
             "p": "Kervan, blok bulmacayı bir yolculuk hikâyesiyle birleştirir. Oyuncu her bölümde tezgâhtaki siparişleri tamamlar, kazandığı yıldızlarla İstanbul'dan Semerkant'a uzanan yol üzerindeki hanları, çarşıları ve köprüleri onarır.",
             "f": [("6 durak", "İstanbul, Bursa, Konya, Kızılırmak, Buhara ve Semerkant; her durağın kendi yapısı ve hikâyesi var."), ("120 bölüm", "Kolaydan çok zora kademeli bölümler, günlük kervan ve özel etkinlikler."), ("Onarım sahneleri", "Her yapı adım adım, ustaların elinde yeniden ayağa kalkar.")],
             "alt": "Kervan oyunundan onarılmış İstanbul Büyük Han sahnesi", "b": ["Oyuncu desteği"], "st": "iOS ve Android sürümleri hazırlanıyor."},
            {"sub": "İstanbul'u yeniden inşa eden müteahhitlik oyunu",
             "p": "Yeni Şehir'de oyuncu küçük bir inşaat firmasıyla başlar. Eski binaların kat maliklerine teklif verir, ihaleyi alır, ekibini büyütür ve ilçe ilçe şehri yeniler.",
             "f": [("10 ilçe, 180 proje", "Her ilçenin kendi binaları, maliyetleri ve rakipleri var."), ("İhale ve pazarlık", "Kat maliklerinin öncelikleri farklıdır; işi doğru teklif getirir."), ("Mahalle hikâyeleri", "Zeyrek'ten Moda'ya, her sokağın yarım kalmış bir sözü var.")],
             "alt": "Yeni Şehir oyununun kapak görseli: Boğaz kıyısında yükselen yeni bina", "b": ["Bilgi alın"], "st": "Geliştirme sürüyor."},
        ],
        "cta_h": "Yazılım ekibine ulaşın",
        "cta_p": "Opselix için demo ve teklif, oyunlarımız için iş birliği ve basın talepleri aynı adresten karşılanır.",
        "wa": "WhatsApp'tan yazın", "copy": "© 2026 Ensoma Tech Mühendislik San. ve Tic.", "subj": "Yazılım — ",
    },
    "en": {
        "title": "Ensoma Tech Software | Opselix, Kervan and Yeni Şehir",
        "desc": "Ensoma Tech software division: the Opselix business management platform and the mobile games Kervan and Yeni Şehir.",
        "eyebrow": "Ensoma Tech · Software",
        "h1": "Software that runs the business, games you keep coming back to.",
        "lead": "Our software division builds three products: Opselix, which brings a company's daily work onto one screen, and our mobile games Kervan and Yeni Şehir.",
        "ind": "Industry", "contact": "Contact", "menu": "Menu", "nav": "Software navigation", "lang": "Language", "home": "Entry screen", "skip": "Skip to content",
        "tags": ["Business software", "Mobile game", "Mobile game"],
        "rozet": ["On the App Store", "In preparation", "In development"],
        "p": [
            {"sub": "Business management software for multi-company groups",
             "p": "Opselix brings sales, inventory, production and finance into a single database. Quote, order, invoice and collection are steps of the same record, and management follows every company from one dashboard.",
             "f": [("One data backbone", "24 modules, from CRM to finance, work on the same records."), ("Many companies, one dashboard", "Group companies stay separate; management sees them together."), ("Web and iPhone", "Runs in the browser and in the iPhone app on the App Store.")],
             "alt": "Opselix dashboard screen", "b": ["Explore industry examples", "View on the App Store"]},
            {"sub": "A Silk Road puzzle",
             "p": "Kervan combines block puzzles with the story of a journey. In each level the player fills the orders on the counter and uses the stars earned to restore the inns, bazaars and bridges along the road from Istanbul to Samarkand.",
             "f": [("6 stops", "Istanbul, Bursa, Konya, Kızılırmak, Bukhara and Samarkand, each with its own building and story."), ("120 levels", "Levels graded from easy to very hard, a daily caravan and special events."), ("Restoration scenes", "Each building rises again step by step in the hands of its craftsmen.")],
             "alt": "Restored Grand Inn of Istanbul scene from Kervan", "b": ["Player support"], "st": "iOS and Android versions are in preparation."},
            {"sub": "A contractor game about rebuilding Istanbul",
             "p": "In Yeni Şehir the player starts with a small construction firm, makes offers to the flat owners of old buildings, wins the tender, grows the team and renews the city district by district.",
             "f": [("10 districts, 180 projects", "Each district has its own buildings, costs and competitors."), ("Tenders and negotiation", "Flat owners have different priorities; the right offer wins the job."), ("Neighbourhood stories", "From Zeyrek to Moda, every street has a promise left unfinished.")],
             "alt": "Yeni Şehir cover art: a new building rising on the Bosphorus shore", "b": ["Get information"], "st": "In development."},
        ],
        "cta_h": "Reach the software team",
        "cta_p": "Demo and quotation requests for Opselix, and partnership and press requests for our games, are handled at the same address.",
        "wa": "Message on WhatsApp", "copy": "© 2026 Ensoma Tech Mühendislik San. ve Tic.", "subj": "Software — ",
    },
    "de": {
        "title": "Ensoma Tech Software | Opselix, Kervan und Yeni Şehir",
        "desc": "Softwarebereich von Ensoma Tech: die Unternehmenssoftware Opselix sowie die Mobile Games Kervan und Yeni Şehir.",
        "eyebrow": "Ensoma Tech · Software",
        "h1": "Software, die den Betrieb steuert. Spiele, die man nicht weglegt.",
        "lead": "Unser Softwarebereich entwickelt drei Produkte: Opselix, das die tägliche Arbeit eines Unternehmens auf einem Bildschirm bündelt, und unsere Mobile Games Kervan und Yeni Şehir.",
        "ind": "Industrie", "contact": "Kontakt", "menu": "Menü", "nav": "Software-Navigation", "lang": "Sprache", "home": "Startauswahl", "skip": "Zum Inhalt",
        "tags": ["Unternehmenssoftware", "Mobile Game", "Mobile Game"],
        "rozet": ["Webdemo", "In Vorbereitung", "In Entwicklung"],
        "p": [
            {"sub": "Unternehmenssoftware für Gruppen mit mehreren Gesellschaften",
             "p": "Opselix führt Vertrieb, Lager, Fertigung und Finanzen in einer Datenbank zusammen. Angebot, Auftrag, Rechnung und Zahlungseingang sind Schritte desselben Datensatzes; die Geschäftsführung verfolgt alle Gesellschaften in einem Dashboard.",
             "f": [("Ein Datenrückgrat", "24 Module von CRM bis Finanzen arbeiten auf denselben Datensätzen."), ("Viele Gesellschaften, ein Dashboard", "Die Gesellschaften bleiben getrennt, die Leitung sieht sie gemeinsam."), ("Webdemo", "Testen Sie die Abläufe direkt im Browser. Die Demo startet auf Türkisch.")],
             "alt": "Dashboard von Opselix", "b": ["Beispiele ansehen", "Im App Store ansehen"]},
            {"sub": "Ein Puzzle entlang der Seidenstraße",
             "p": "Kervan verbindet Block-Puzzles mit der Geschichte einer Reise. In jedem Level erfüllt der Spieler die Bestellungen am Stand und setzt die gewonnenen Sterne ein, um Karawansereien, Basare und Brücken zwischen Istanbul und Samarkand instand zu setzen.",
             "f": [("6 Stationen", "Istanbul, Bursa, Konya, Kızılırmak, Buchara und Samarkand, jede mit eigenem Bauwerk und eigener Geschichte."), ("120 Level", "Von leicht bis sehr schwer gestaffelt, dazu tägliche Karawane und Sonderereignisse."), ("Restaurierungsszenen", "Jedes Bauwerk entsteht Schritt für Schritt unter den Händen der Handwerker neu.")],
             "alt": "Szene aus Kervan: die restaurierte Große Karawanserei in Istanbul", "b": ["Spieler-Support"], "st": "Versionen für iOS und Android sind in Vorbereitung."},
            {"sub": "Ein Bauunternehmer-Spiel über den Neubau Istanbuls",
             "p": "In Yeni Şehir beginnt der Spieler mit einer kleinen Baufirma, unterbreitet den Wohnungseigentümern alter Gebäude Angebote, gewinnt die Ausschreibung, baut sein Team aus und erneuert die Stadt Bezirk für Bezirk.",
             "f": [("10 Bezirke, 180 Projekte", "Jeder Bezirk hat eigene Gebäude, Kosten und Wettbewerber."), ("Ausschreibung und Verhandlung", "Eigentümer setzen unterschiedliche Prioritäten; das passende Angebot bringt den Auftrag."), ("Geschichten aus dem Viertel", "Von Zeyrek bis Moda hat jede Straße ein unerfülltes Versprechen.")],
             "alt": "Titelbild von Yeni Şehir: ein Neubau am Ufer des Bosporus", "b": ["Informationen anfordern"], "st": "In Entwicklung."},
        ],
        "cta_h": "Kontakt zum Softwareteam",
        "cta_p": "Demo- und Angebotsanfragen zu Opselix sowie Kooperations- und Presseanfragen zu unseren Spielen laufen über dieselbe Adresse.",
        "wa": "Per WhatsApp schreiben", "copy": "© 2026 Ensoma Tech Mühendislik San. ve Tic.", "subj": "Software — ",
    },
    "ru": {
        "title": "Ensoma Tech — программное обеспечение | Opselix, Kervan и Yeni Şehir",
        "desc": "Программное направление Ensoma Tech: система управления бизнесом Opselix и мобильные игры Kervan и Yeni Şehir.",
        "eyebrow": "Ensoma Tech · ПО",
        "h1": "ПО, которое управляет бизнесом. Игры, от которых не оторваться.",
        "lead": "Наше программное направление разрабатывает три продукта: Opselix, собирающий ежедневную работу компании на одном экране, и мобильные игры Kervan и Yeni Şehir.",
        "ind": "Промышленность", "contact": "Контакты", "menu": "Меню", "nav": "Меню раздела ПО", "lang": "Язык", "home": "Экран выбора", "skip": "К содержанию",
        "tags": ["Бизнес-ПО", "Мобильная игра", "Мобильная игра"],
        "rozet": ["В App Store", "Готовится", "В разработке"],
        "p": [
            {"sub": "Система управления бизнесом для групп компаний",
             "p": "Opselix объединяет продажи, склад, производство и финансы в одной базе данных. Предложение, заказ, счёт и оплата — этапы одной записи, а руководство видит состояние всех компаний на одной панели.",
             "f": [("Единая основа данных", "24 модуля, от CRM до финансов, работают с одними и теми же записями."), ("Много компаний, одна панель", "Компании группы разделены, руководство видит их вместе."), ("Веб и iPhone", "Работает в браузере и в приложении для iPhone из App Store.")],
             "alt": "Экран панели Opselix", "b": ["Примеры по отраслям", "Открыть в App Store"]},
            {"sub": "Головоломка Шёлкового пути",
             "p": "Kervan соединяет блочную головоломку с историей путешествия. На каждом уровне игрок выполняет заказы на прилавке и за заработанные звёзды восстанавливает караван-сараи, базары и мосты на пути из Стамбула в Самарканд.",
             "f": [("6 остановок", "Стамбул, Бурса, Конья, Кызылырмак, Бухара и Самарканд — у каждой своё здание и своя история."), ("120 уровней", "Уровни от лёгких до очень сложных, ежедневный караван и особые события."), ("Сцены восстановления", "Каждое здание шаг за шагом поднимается заново в руках мастеров.")],
             "alt": "Сцена из Kervan: восстановленный Большой хан в Стамбуле", "b": ["Поддержка игроков"], "st": "Версии для iOS и Android готовятся."},
            {"sub": "Игра о подрядчике, который заново строит Стамбул",
             "p": "В Yeni Şehir игрок начинает с небольшой строительной фирмы: делает предложения владельцам квартир в старых домах, выигрывает тендер, расширяет команду и обновляет город район за районом.",
             "f": [("10 районов, 180 проектов", "В каждом районе свои здания, затраты и конкуренты."), ("Тендеры и переговоры", "У владельцев разные приоритеты; заказ приносит верное предложение."), ("Истории кварталов", "От Зейрека до Моды у каждой улицы есть невыполненное обещание.")],
             "alt": "Обложка Yeni Şehir: новое здание на берегу Босфора", "b": ["Запросить информацию"], "st": "В разработке."},
        ],
        "cta_h": "Связаться с командой ПО",
        "cta_p": "Запросы на демонстрацию и коммерческое предложение по Opselix, а также запросы о сотрудничестве и от прессы по играм принимаются по одному адресу.",
        "wa": "Написать в WhatsApp", "copy": "© 2026 Ensoma Tech Mühendislik San. ve Tic.", "subj": "ПО — ",
    },
    "ar": {
        "title": "برمجيات Ensoma Tech | Opselix و Kervan و Yeni Şehir",
        "desc": "قسم البرمجيات في Ensoma Tech: نظام إدارة الأعمال Opselix ولعبتا الهاتف Kervan و Yeni Şehir.",
        "eyebrow": "Ensoma Tech · البرمجيات",
        "h1": "برمجيات تدير العمل، وألعاب لا تُترك من اليد.",
        "lead": "يطوّر قسم البرمجيات لدينا ثلاثة منتجات: Opselix الذي يجمع العمل اليومي للشركة في شاشة واحدة، ولعبتا الهاتف Kervan و Yeni Şehir.",
        "ind": "الصناعة", "contact": "اتصل بنا", "menu": "القائمة", "nav": "قائمة البرمجيات", "lang": "اللغة", "home": "شاشة الدخول", "skip": "انتقل إلى المحتوى",
        "tags": ["برمجيات الأعمال", "لعبة هاتف", "لعبة هاتف"],
        "rozet": ["على App Store", "قيد التحضير", "قيد التطوير"],
        "p": [
            {"sub": "نظام إدارة أعمال للمجموعات متعددة الشركات",
             "p": "يجمع Opselix المبيعات والمخزون والإنتاج والمالية في قاعدة بيانات واحدة. العرض والطلب والفاتورة والتحصيل مراحل للسجل نفسه، وتتابع الإدارة حالة جميع الشركات من لوحة واحدة.",
             "f": [("عمود بيانات واحد", "24 وحدة من إدارة العملاء إلى المالية تعمل على السجلات نفسها."), ("شركات متعددة، لوحة واحدة", "تبقى شركات المجموعة منفصلة وتراها الإدارة معاً."), ("الويب و iPhone", "يعمل من المتصفح ومن تطبيق iPhone على App Store.")],
             "alt": "شاشة لوحة Opselix", "b": ["استكشف أمثلة القطاعات", "عرض على App Store"]},
            {"sub": "أحجية طريق الحرير",
             "p": "تجمع Kervan بين أحجية المكعبات وقصة رحلة. في كل مرحلة يُكمل اللاعب الطلبات على المنضدة، وبالنجوم التي يكسبها يرمّم الخانات والأسواق والجسور على الطريق من إسطنبول إلى سمرقند.",
             "f": [("6 محطات", "إسطنبول وبورصة وقونية وقيزيل إرماق وبخارى وسمرقند، ولكل محطة مبناها وقصتها."), ("120 مرحلة", "مراحل متدرجة من السهل إلى الصعب جداً، وقافلة يومية وفعاليات خاصة."), ("مشاهد الترميم", "ينهض كل مبنى من جديد خطوة بخطوة على أيدي الحرفيين.")],
             "alt": "مشهد من Kervan: الخان الكبير في إسطنبول بعد الترميم", "b": ["دعم اللاعبين"], "st": "نسختا iOS و Android قيد التحضير."},
            {"sub": "لعبة مقاول يعيد بناء إسطنبول",
             "p": "في Yeni Şehir يبدأ اللاعب بشركة بناء صغيرة، يقدّم العروض لمالكي الشقق في المباني القديمة، يفوز بالمناقصة، يكبّر فريقه ويجدّد المدينة حياً بعد حي.",
             "f": [("10 أحياء، 180 مشروعاً", "لكل حي مبانيه وتكاليفه ومنافسوه."), ("المناقصة والتفاوض", "تختلف أولويات المالكين، والعرض المناسب هو ما يجلب العمل."), ("قصص الأحياء", "من زيرك إلى مودا، لكل شارع وعد لم يكتمل.")],
             "alt": "غلاف Yeni Şehir: مبنى جديد يرتفع على شاطئ البوسفور", "b": ["اطلب معلومات"], "st": "قيد التطوير."},
        ],
        "cta_h": "تواصل مع فريق البرمجيات",
        "cta_p": "طلبات العرض التوضيحي وعروض الأسعار لـ Opselix، وطلبات الشراكة والإعلام لألعابنا، تُستقبل على العنوان نفسه.",
        "wa": "راسلنا على واتساب", "copy": "© 2026 Ensoma Tech Mühendislik San. ve Tic.", "subj": "Software — ",
    },
}

URUN = [
    {"id": "opselix", "ad": "Opselix", "simge": "opselix-simge.webp", "gorsel": "opselix-pano.webp", "w": 520, "h": 828, "tel": True},
    {"id": "kervan", "ad": "Kervan", "simge": "kervan-simge.webp", "gorsel": "kervan-han.webp", "w": 1100, "h": 733, "tel": False},
    {"id": "yeni-sehir", "ad": "Yeni Şehir", "simge": "yenisehir-simge.webp", "gorsel": "yenisehir-kapak.webp", "w": 900, "h": 900, "tel": False},
]

E = html.escape


def wa_link(lang: str) -> str:
    src = (ROOT if lang == "tr" else ROOT / lang) / "index.html"
    m = re.search(r'<a class="wa".*?</a>', src.read_text(encoding="utf-8"), re.S)
    return m.group(0) if m else ""


def render(lang: str) -> str:
    c, m, g = T[lang], LANG_META[lang], GATE[lang]
    up = "../" * SW_PATH[lang].count("/")
    home = up + ("" if lang == "tr" else m["path"])
    canonical = f"{BASE_URL}/{SW_PATH[lang]}"
    fonts = ("https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800"
             "&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600")
    if lang == "ar":
        fonts += "&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700"
    fonts += "&display=swap"
    hreflang = "\n".join(
        f'<link rel="alternate" hreflang="{LANG_META[l]["hreflang"]}" href="{BASE_URL}/{SW_PATH[l]}">' for l in LANG_ORDER
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE_URL}/{SW_PATH["en"]}">'
    langs = "".join(
        f'<a href="{up}{SW_PATH[l]}" lang="{l}" hreflang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{LANG_META[l]["code"]}</a>'
        for l in LANG_ORDER
    )
    mail = "mailto:info@ensomatech.com?subject=" + c["subj"].replace(" ", "%20")
    product = f"https://opselix.com/solutions/{lang}/"
    btns = [
        f'<a class="btn btn-p" href="{E(APP_STORE)}" target="_blank" rel="noopener">{E(c["p"][0]["b"][1])} <svg><use href="#arr"/></svg></a>'
        f'<a class="btn btn-g" href="{product}" target="_blank" rel="noopener">{E(c["p"][0]["b"][0])} <svg><use href="#arr"/></svg></a>',
        f'<a class="btn btn-g" href="{up}kervan/">{E(c["p"][1]["b"][0])} <svg><use href="#arr"/></svg></a>',
        f'<a class="btn btn-g" href="{mail}Yeni%20%C5%9Eehir">{E(c["p"][2]["b"][0])} <svg><use href="#arr"/></svg></a>',
    ]
    if lang == "de":
        btns[0] = (
            f'<a class="btn btn-p" href="{product}">{E(c["p"][0]["b"][0])} <svg><use href="#arr"/></svg></a>'
            '<a class="btn btn-g" href="https://crmalmita.com/" target="_blank" rel="noopener">Webdemo öffnen <svg><use href="#arr"/></svg></a>'
        )
    cards = "".join(
        f'<a class="yz-kart rv" style="--d:{i * .08:.2f}s" href="#{u["id"]}" data-u="{u["id"]}">'
        f'<img src="{up}assets/yz/{u["simge"]}" alt="" width="160" height="160">'
        f'<small>{E(c["tags"][i])}</small><b>{u["ad"]}</b><span>{E(c["p"][i]["sub"])}</span>'
        f'<em class="yz-rozet">{E(c["rozet"][i])}</em></a>'
        for i, u in enumerate(URUN)
    )
    secs = ""
    for i, u in enumerate(URUN):
        p = c["p"][i]
        feats = "".join(f"<div><b>{E(t)}</b><p>{E(d)}</p></div>" for t, d in p["f"])
        st = f'<p class="yz-durum">{E(p["st"])}</p>' if p.get("st") else ""
        secs += f'''
<section class="yz-urun" id="{u["id"]}" data-u="{u["id"]}">
  <div class="wrap">
    <div class="yz-bas rv">
      <img src="{up}assets/yz/{u["simge"]}" alt="" width="160" height="160" loading="lazy">
      <span class="yz-rozet">{E(c["tags"][i])} · {E(c["rozet"][i])}</span>
      <h2>{u["ad"]}</h2>
      <p class="yz-alt">{E(p["sub"])}</p>
      <p class="lead">{E(p["p"])}</p>
    </div>
    <figure class="yz-gorsel{" tel" if u["tel"] else ""} rv"><img src="{up}assets/yz/{u["gorsel"]}" alt="{E(p["alt"])}" width="{u["w"]}" height="{u["h"]}" loading="lazy"></figure>
    <div class="yz-oz rv">{feats}</div>
    <div class="yz-dgm rv">{btns[i]}</div>
    {st}
  </div>
</section>'''
    nav = "".join(f'<a href="#{u["id"]}">{u["ad"]}</a>' for u in URUN)
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{m["dir"]}" class="no-js">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(c["title"])}</title>
<meta name="description" content="{E(c["desc"])}">
<meta name="theme-color" content="#0a121d">
<link rel="canonical" href="{canonical}">
{hreflang}
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE_URL}/assets/i/og.jpg">
<meta property="og:locale" content="{m["og_locale"]}">
<meta property="og:site_name" content="Ensoma Tech">
<meta property="og:title" content="{E(c["title"])}">
<meta property="og:description" content="{E(c["desc"])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{up}assets/i/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{fonts}" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/css/style.css?v={CSS_VER}">
<script>document.documentElement.classList.remove('no-js')</script>
</head>
<body class="yz">
<a class="skip" href="#icerik">{E(c["skip"])}</a>

<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="arr" viewBox="0 0 18 18"><path d="M2 9h13M10 4l5 5-5 5"/></symbol>
</svg>

<header class="hdr" id="hdr">
  <div class="wrap">
    <a href="{home}#kapi" class="brand" aria-label="{E(c["home"])}">
      <img src="{up}assets/i/mark.png" alt="" width="190" height="240">
      <span><b>ENSOMA <i>TECH</i></b><small>ENGINEERING • SOFTWARE • MACHINERY</small></span>
    </a>
    <button class="burger" id="burger" aria-label="{E(c["menu"])}" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{E(c["nav"])}">
      {nav}
      <a href="{home}#ust" class="nav-en">{E(g["ind"])}</a>
      <a href="#iletisim" class="btn btn-p">{E(c["contact"])}</a>
      <div class="lang" role="group" aria-label="{E(c["lang"])}">{langs}</div>
    </nav>
  </div>
</header>

<main id="icerik">
<section class="yz-hero" id="ust">
  <div class="wrap">
    <p class="eyebrow yz-gir">{E(c["eyebrow"])}</p>
    <h1 class="yz-gir" style="--d:.06s">{E(c["h1"])}</h1>
    <p class="lead yz-gir" style="--d:.12s">{E(c["lead"])}</p>
    <div class="yz-uc">{cards}</div>
  </div>
</section>
{secs}

<section class="yz-urun yz-cta" id="iletisim">
  <div class="wrap">
    <div class="yz-bas rv">
      <h2>{E(c["cta_h"])}</h2>
      <p class="lead">{E(c["cta_p"])}</p>
    </div>
    <div class="yz-dgm rv">
      <a class="btn btn-p" href="{mail}">info@ensomatech.com <svg><use href="#arr"/></svg></a>
      <a class="btn btn-g" href="tel:+905333058672">+90 533 305 86 72</a>
    </div>
  </div>
</section>
</main>

<footer class="yz-ftr">
  <div class="wrap">
    <span>{E(c["copy"])}</span>
    <span><a href="{home}#kapi">{E(c["home"])}</a> · <a href="{home}#ust">{E(g["ind"])}</a> · <a href="{up}kervan/gizlilik.html">Kervan · Privacy</a></span>
  </div>
</footer>

{wa_link(lang)}
<script>
(function(){{
  var hdr=document.getElementById('hdr'),burger=document.getElementById('burger'),nav=document.getElementById('nav');
  function onScroll(){{hdr.classList.toggle('solid',window.scrollY>24)}}
  onScroll();window.addEventListener('scroll',onScroll,{{passive:true}});
  function closeNav(){{nav.classList.remove('open');burger.setAttribute('aria-expanded','false')}}
  burger.addEventListener('click',function(){{var o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o)}});
  nav.addEventListener('click',function(e){{if(e.target.closest('a'))closeNav()}});
  document.addEventListener('keydown',function(e){{if(e.key==='Escape')closeNav()}});
  var rv=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){{
    var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -6% 0px',threshold:.06}});
    rv.forEach(function(el){{io.observe(el)}});
    var links=[].slice.call(nav.querySelectorAll('a[href^="#"]:not(.btn)'));
    var so=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting)links.forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)}})}})}},{{rootMargin:'-45% 0px -50% 0px'}});
    links.forEach(function(a){{var s=document.querySelector(a.getAttribute('href'));if(s)so.observe(s)}});
  }}else rv.forEach(function(el){{el.classList.add('in')}});
}})();
</script>
</body>
</html>
'''


def main() -> None:
    for lang in LANG_ORDER:
        out = ROOT / SW_PATH[lang]
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(render(lang), encoding="utf-8")
    print("Yazılım:", [SW_PATH[l] for l in LANG_ORDER])


if __name__ == "__main__":
    main()

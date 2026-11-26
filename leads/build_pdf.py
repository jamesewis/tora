#!/usr/bin/env python3
"""Build Client_Database_Verified.pdf: python3 build_pdf.py (needs google-chrome on PATH)."""
import html, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))


def tg(handle, note=""):
    h = handle.lstrip("@")
    tail = f" <span class='n'>({note})</span>" if note else ""
    return f"<b>Telegram</b> <a href='https://t.me/{h}'>@{h}</a>{tail}"


def link(url, text=None):
    return f"<a href='{url}'>{html.escape(text or url.split('//', 1)[-1].rstrip('/'))}</a>"


def mail(addr):
    return f"<a href='mailto:{addr}'>{addr}</a>"


NO_TG = "<span class='n'>No Telegram or VK found</span>"

# who, contact, site, why, need are HTML strings
PRIORITY = [
    dict(name="«Фата Моргана»", city="Moscow", fit="A", who="Premium restaurant-lounge in a three-storey mansion at Малая Никитская 24 стр. 4. Opened 12 Nov 2026. Founder: Ляйсан Валиева, who also runs Rodina Moskva.",
         contact=[tg("fatamorganarest", "account — you can write directly"), "+7 923 554-98-78", mail("fatamorganaworldwide@gmail.com"), "Instagram @fatamorgana.rest"],
         site=f"{link('https://fatamorgana.rest')} — a placeholder. 211 characters of text, two links (menu, wine list), no table booking, no Telegram or VK link, a gmail address as the contact.",
         why="Brand-new premium venue with no real website in its first month; the owner already runs a second venue. Revenue not found. One map listing showed it as temporarily closed, so confirm it is operating before you write.",
         need="A full site: menu and wine list, table and VIP-room booking, events page, Russian and English versions."),
    dict(name="Concept Store", city="Moscow", fit="A", who="Two-floor multibrand store of independent Russian designers at ул. Костикова 4к2 (ЖК Lucky). Opened Nov 2026. Sells LEBEDEVA COLLECTION, CHIENNE, Anna Quanto, AUDREY STYLE, ILAYA, HYPNOTIZED and others.",
         contact=[tg("conceptstore42", "channel, 1,048 subscribers — the channel says it does not answer private messages, so call or message the number"), "8 (916) 286-85-07", "<span class='n'>Owner and legal entity not found</span>"],
         site="No website. The only address a directory lists for it (conceptstoresc.ru) does not exist.",
         why="No site at all one month after opening. The launch article was paid PR and mentions franchise and international plans, so there is a marketing budget. Revenue not found.",
         need="Multibrand catalog with brand pages and in-store pickup or reservation; later a franchise landing page."),
    dict(name="Частная школа им. М. В. Ломоносова", city="Perm", fit="A", who="Private school (лицей), grades 1–11, at ул. Максима Горького 47А. Tuition 520–700 thousand ₽ a year. Director: Денисова Надежда Алексеевна.",
         contact=[tg("vivatlomonosov", "channel, 367 subscribers"), f"<b>VK</b> {link('https://vk.com/lyceum.lomonosova')}", mail("2472220@mail.ru"), "+7 (342) 247-22-20", "+7 992 209-08-96 <span class='n'>(given on the price page as a Telegram number; not re-checked)</span>"],
         site=f"{link('https://ломоносов.com')} — the footer says © 1993–2019 while the price page shows the 2026–27 year. No online application form; contact is by phone.",
         why="Revenue 111.0 M ₽ in 2024 (Saby), growing every year since 2018. High fees, and admissions still run by phone.",
         need="Admissions site: online application, entrance-test booking, tuition calculator, parents' section."),
    dict(name="Yakimov group (бутик-отель «Якимов»)", city="Vologda", fit="A", who="Family group of Герман and Лариса Якимовы: boutique hotel «Якимов» (ул. Пролетарская 1), café «Бюро», 16 flower shops «Лара», several restored wooden houses.",
         contact=[tg("yakimovhotel", "account — you can write directly"), f"<b>VK</b> {link('https://vk.com/yakimovhotel')}", mail("yakimov-hotel@yandex.ru"), "+7 (817) 255-00-05"],
         site=f"{link('https://yakimov-hotel.ru')} — works, with a booking widget, but does not mention the new hotel. {link('https://yakimov.site')} — a history page for the group with no contacts at all.",
         why="A second hotel (Дом Засецких, 5 rooms) opens for booking in late December 2026, and neither site covers it. The owners fund restorations themselves. Revenue not found.",
         need="One site for the whole group (two hotels, café, houses) with booking for the new property and gift certificates."),
    dict(name="Детский сад «Разумка»", city="Volgograd", fit="A", who="Private kindergarten founded in 2012, 32,000 ₽ a month. Director since 21 Oct 2026: Матасова Ольга Владимировна.",
         contact=[f"<b>Telegram</b> {link('https://t.me/+oZr-Ec3Xf_U1ZTFi', 't.me/+oZr-Ec3Xf_U1ZTFi')} <span class='n'>(invite link from the site)</span>", f"<b>VK</b> {link('https://vk.com/sad_razumka')}", mail("razumka2012@mail.ru"), "<span class='n'>No phone on the site</span>"],
         site=f"{link('https://sadrazumka.ru')} — a single page that says the site “is under development”. No phone, and the city is not named.",
         why="Revenue 45.0 M ₽ in 2025 (Saby) and a new director. The unfinished site is the first thing a parent sees. Smaller budget than the schools above.",
         need="A finished site: groups, prices, sign-up for a tour, phone and messengers."),
    dict(name="Стоматология «Новая Эра»", city="Voronezh", fit="B", who="Dental network: three clinics in Voronezh and one in Нововоронеж, open around the clock. Founded 2010. Director: Жабин Василий Александрович.",
         contact=[tg("eranew_voronezh", "channel, 56 subscribers"), f"<b>VK</b> {link('https://vk.com/eranew_med')}", mail("mail@eranew-med.ru"), "(473) 238-01-68", "+7 (908) 146-79-63 <span class='n'>(Минская 83 clinic)</span>"],
         site=f"{link('https://eranew-med.ru')} — launched in 2015. Has prices and doctors and works on mobile, but appointments are by phone only.",
         why="Revenue 89.1 M ₽ in 2025, up from 54.7 M in 2023 (Saby). Four round-the-clock clinics without online booking.",
         need="Online booking, a page per clinic, treatment cost calculator."),
    dict(name="ATELIERMARU", city="Moscow", fit="B", who="Women's clothing brand with its own production. First store opened June 2026 at Большая Дмитровка 11, plus a showroom on Трёхгорный Вал. Founder: Ирина Логвинова.",
         contact=[tg("ateliermaru", "channel, 8,367 subscribers"), mail("info@ateliermaru.ru"), "+7 916 065 06 76"],
         site=f"{link('https://ateliermaru.ru')} — a good-looking Tilda catalog, but an order is a request that a manager confirms by hand. No online payment.",
         why="Expensive street location and a large Telegram audience, yet the shop cannot take payment. Revenue not found. They may want to keep their current design.",
         need="A real online store: payment, sizes and stock, fitting-room booking, loyalty."),
    dict(name="Детский сад «Колибри»", city="Chelyabinsk", fit="B", who="Premium private kindergarten in three cottages at ул. Ижевская 89в; the same team runs a private school. Director: Майбородина Юлия Евгеньевна.",
         contact=[tg("kolibrieducation74", "channel, 197 subscribers"), f"<b>VK</b> {link('https://vk.com/sadik_kolibri')}", mail("info@sadik-kolibri.ru"), "+7 (351) 750-60-77"],
         site=f"{link('https://sadik-kolibri.ru')} — footer says © 2014–2019. It works and has a tour form, so it is dated rather than broken.",
         why="Revenue 158.4 M ₽ in 2025 (Saby), three times the 2017 figure, with a site that has not changed since 2019.",
         need="Redesign with prices, groups, virtual tour and a waiting-list form; possibly one site for kindergarten and school."),
    dict(name="Coffee Dream", city="Kazan", fit="B", who="Coffee chain with five outlets: three in Kazan, one in Азнакаево, one in Альметьевск. From the other assistant's list — the only entry there that passed the check.",
         contact=[tg("coffeedream1", "channel, 2,110 subscribers"), mail("coffeedreamkazan@yandex.ru"), "+7 (919) 690-27-26"],
         site="No real website. The only page is an automatic 2GIS stub with the name and nothing else.",
         why="Five outlets and an active Telegram audience, but no site. Legal entity and revenue not found.",
         need="Brand site with menu and outlet map, delivery or pre-order, loyalty programme."),
    dict(name="Aleida", city="Moscow", fit="B", who="Children's fashion brand (girls' dresses 4,500–18,500 ₽). Showroom on Малая Бронная opened in January 2026. Founders: Alex and Saida.",
         contact=[tg("aleidaonline", "account named SAIDA — you can write directly"), f"<b>WhatsApp</b> {link('https://wa.me/79099805040', 'wa.me/79099805040')}", f"<b>VK</b> {link('https://vk.com/aleidaonline')}", mail("info@aleidaonline.ru"), "8 (909) 946-00-03"],
         site=f"{link('https://aleidaonline.ru')} — a working online store, but the page title spells the brand “Aleidia” and it runs a WordPress version from early 2024.",
         why="Premium location and prices; the store works, so this is a refresh, not a rescue. Revenue not found.",
         need="Fix and refresh the store, lookbook, fitting booking; a support contract."),
]

BIG = [
    dict(name="Авиатех-М", city="Kazan", fit="A", who="Precision metalworking on CNC machines (DMG MORI park), resident of the Khimgrad technopolis.",
         contact=[mail("proizvodstvo@aviateh-m.ru") + " <span class='n'>(orders)</span>", mail("aviatehmpr@yandex.ru") + " <span class='n'>(reception)</span>", "+7 (843) 212-52-61", NO_TG],
         site=f"{link('https://aviateh-m.ru')} — runs a 2017 version of WordPress, and the home page shows a raw error, <i>[contact-form-7 404 \"Not Found\"]</i>, where the request form should be.",
         why="Revenue 685 M ₽ (Saby; may include trading). The broken form is losing them enquiries today, which makes an easy first conversation.",
         need="Fix the form as a small first job, then a current corporate site: capabilities, equipment, quote request with drawing upload."),
    dict(name="«Модуль»", city="Yekaterinburg / Nizhny Tagil", fit="A", who="Manufacturer of transformer substations with seven regional sales offices. Director: Дегтярев Павел Николаевич.",
         contact=[tg("modul_bktp", "channel, 94 subscribers"), f"<b>VK</b> {link('https://vk.com/modul_bktp')}", mail("zakaz@bktp.ru"), mail("modul@bktp.ru"), "+7 (343) 214-90-11"],
         site=f"{link('https://bktp.ru')} — no mobile layout; a 24 KB home page.",
         why="Revenue about 1.8 B ₽ (Saby). New workshop opened April 2025. Buyers and engineers open the site from phones on site visits.",
         need="Mobile-ready corporate site, product selector with quote request, a page per regional office."),
    dict(name="НПП «Ирвис»", city="Kazan", fit="B", who="Maker of gas and steam flow meters, 73 staff. Director: Кратиров Дмитрий Вячеславович.",
         contact=[tg("irvisooonpp", "channel, 185 subscribers"), mail("marina@gorgaz.ru") + " <span class='n'>(sales)</span>", "+7 (843) 212-56-31"],
         site=f"{link('https://gorgaz.ru')} — built on 66 layout tables with no mobile version. The content is rich but hard to use.",
         why="Revenue about 1.13 B ₽ (Saby). The site is kept up to date, so someone there cares about it, but the technology is 15 years old.",
         need="Responsive redesign, product catalog with documents, section for dealers and service centres."),
    dict(name="ПТО «Медтехника»", city="Kazan", fit="B", who="Maker of surgical instruments and titanium implants since 1992. Director: Щербаков Виктор Дмитриевич.",
         contact=[mail("medtech@medtech.ru"), "+7 (843) 557-39-37", "+7 (843) 560-57-24", NO_TG],
         site=f"{link('https://medtech.ru')} — footer says © 2018, no mobile layout. Has an English version.",
         why="Revenue 701 M ₽ and profit 52 M ₽ in 2025, 285 staff (registry aggregator). Started serial production of a new instrument line in June 2026.",
         need="Responsive catalog with specifications, price request, distributor section."),
]

KZ = [
    dict(name="ARDALA / KRIGER", city="Almaty", fit="B", who="Ethnic-casual clothing line by Сергей Кригер, founder of the leather brand KRIGER. First boutique opened May 2026.",
         contact=[f"<b>WhatsApp</b> {link('https://wa.me/77774908208', 'wa.me/77774908208')}", "Instagram @ardala.kz", mail("kriger_brand@mail.ru"), "+7 771 131-07-12", "<span class='n'>No Telegram found</span>"],
         site=f"{link('https://ardala.kz')} — Tilda catalog; the checkout asks for name, email and phone and has no payment step.",
         why="New boutique, products at 18,000–48,900 ₸, and advertising tags on the site show they already pay for traffic that cannot check out.",
         need="Checkout with Kaspi payment and instalments, stock and sizes, a site for KRIGER itself."),
    dict(name="Korkem Experience Store", city="Almaty", fit="B", who="Concept store and art space in the centre of Almaty; 4.9 rating from 104 reviews on 2GIS.",
         contact=[mail("info@korkem.store"), "+7 707 608-43-15", "Instagram @korkemstorekz", "<span class='n'>A Telegram channel @korkemstore exists but I could not confirm it is theirs</span>"],
         site=f"{link('https://korkem.store')} — orders go through a request form with no payment; stray English text on the home page.",
         why="Premium location and international press. Revenue not found.",
         need="Proper online checkout with Kaspi payment; cleaned-up catalog."),
    dict(name="Telli", city="Almaty", fit="C", who="Cosmetics retailer and factory of Асель Тасмагамбетова. In August 2026 she announced a switch to a pharmacy format.",
         contact=[f"<b>WhatsApp</b> {link('https://wa.me/77015753312', 'wa.me/77015753312')}", "Instagram @tellikz", "+7 727 311-29-24", mail("contacts@telliondiris.kz") + " <span class='n'>(factory)</span>"],
         site=f"{link('https://telli.kz')} — an old store that still describes the previous concept; no working email in its code.",
         why="A rebrand that the site does not reflect. The owner publicly cites weak demand and high costs, so the budget may be tight.",
         need="New store for the new format, with Kaspi payment and delivery."),
    dict(name="Стоматология ЕОК", city="Almaty", fit="C", who="Dental clinic with its own lab; second premises opened September 2026.",
         contact=[f"<b>WhatsApp</b> {link('https://wa.me/77054119191', 'wa.me/77054119191')}", "Instagram @eokdent", mail("eokdent@mail.ru"), "+7 727 311-91-91"],
         site=f"{link('https://eokdent.kz')} — footer says © 2022; appointments by phone only.",
         why="Expanding, but the current site is workable. No figures found.",
         need="Online booking and a WhatsApp-connected patient flow."),
]

RESERVE = [
    ("Тимофеевские бани — Voronezh<br><span class='n'>Bathhouse complex with restaurant, opened Sep 2026</span>", [tg("Timofeevskie", "channel, 1,177"), mail("Tws08@yandex.ru"), "+7 952 100-10-80"], f"{link('https://banitim.ru')} — modern, but “booking” is only a callback form", "About 150 M ₽ invested (regional press)", "Online sale of time slots with payment, gift cards"),
    ("Britzo / Baraka Russia — Moscow<br><span class='n'>Jewelry boutiques; new Baraka boutique Nov 2026</span>", [tg("britzo_manager", "account"), tg("britzo", "channel, 1,486"), mail("info@britzo.ru")], f"{link('https://britzo.ru')} — dated; the Russian Baraka address does not exist", "Premium, several cities. Revenue not found", "Russian Baraka site with local contacts and boutique finder"),
    ("Тиоком-Герметик — Kazan<br><span class='n'>Sealant manufacturer, 62 staff</span>", [mail("thiocom-germetik@mail.ru"), "(843) 227-41-83", "No Telegram found"], f"{link('https://thiocom.ru')} — tables, no mobile version, no phone on the page", "Revenue 711 M ₽ in 2025, but profit fell to 6 M", "Responsive corporate site with product catalog"),
    ("LEBEDEVA COLLECTION — Moscow<br><span class='n'>Clothing brand, stores in three places</span>", [tg("ZlataSiii", "account that takes orders"), tg("lebedevacollection", "channel, 3,052"), "+7 961 526-77-77"], f"{link('https://lebedevacollection.ru')} — bare catalog with no phone, email or address", "Three physical points. Revenue not found", "Store pages, contacts, stock across locations"),
    ("Platinum Lab — Moscow / St Petersburg<br><span class='n'>Platinum jewelry, own production</span>", [tg("platinum_lab", "account"), mail("order@platinumlab.ru"), "8 800 555-09-50"], f"{link('https://platinumlab.ru')} — works, looks dated", "Revenue 354 M ₽ in 2025; sources also show 7.7 M ₽ tax arrears, so take a prepayment", "Showroom booking, app or loyalty rather than a rebuild"),
    ("STRELNIK — Kaliningrad / St Petersburg<br><span class='n'>Amber jewelry; St Petersburg store Nov 2026</span>", [tg("strelnik_jewelry", "channel, 4,485"), mail("shop@strelnik.ru"), "+7 995 339-86-52"], f"{link('https://strelnik.ru')} — a proper online store", "Expanding (also Shanghai). Site is fine", "App, loyalty, Chinese-language pages"),
    ("HYPNOTIZED — Moscow<br><span class='n'>Clothing brand, showroom on Никольская</span>", [tg("Hypnotizedru", "channel, 131"), mail("hypnotized.ru@mail.ru"), "+7 (963) 715-55-01"], f"{link('https://hypnotizedforwomen.ru')} — works, but still shows template contacts (example@mail.ru)", "Young business (registered Nov 2024)", "Clean-up, store pages; small job"),
    ("А.Гиза browstudio — Kazan<br><span class='n'>Two brow studios; from the other list</span>", [tg("albinagiza", "founder's account"), tg("giza_studio", "studio account"), mail("info@albinagiza.ru")], "albinagiza.ru — unfinished, returns an error; booking runs through Taplink and Dikidi", "Founder also teaches; dead domain is a trigger. Revenue not found", "Brand landing with courses and booking; small job"),
    ("GROTT BASE — Moscow<br><span class='n'>Restaurant of a Yekaterinburg group, opened Oct 2026</span>", [tg("grottbase", "channel, 52"), "+7 (495) 161-00-09"], f"{link('https://grottbase.ru')} — one page with a booking button", "Group-backed; may have its own team", "Banquets, gift certificates, loyalty"),
    ("Ясная Гора — Tula region<br><span class='n'>Glamping with brewery and restaurant</span>", [tg("yasnayagora", "channel, 562"), mail("yasnayagora@yandex.ru"), "+7 (915) 173-40-59"], f"{link('https://www.yasnayagora.ru')} — acceptable, has booking", "150 M ₽ invested per press; site already fine", "Restaurant and brewery pages for the planned expansion"),
    ("Ветцентр «21 век» — Omsk<br><span class='n'>24-hour vet clinic with hotel and shop</span>", [f"<b>VK</b> {link('https://vk.com/vetklinika21vek')}", "+7 (3812) 21-22-56", "No Telegram or email found"], f"{link('https://www.vetcentromsk.ru')} — footer says © 2000–2017, no prices visible", "Large clinic by reviews; revenue not confirmed", "Price list, online booking, doctors, hotel booking"),
    ("«Домащенко и Партнеры» — Krasnodar<br><span class='n'>Law bureau, 12 lawyers</span>", [mail("office@dplegal.ru"), "+7 (800) 77 00 222", "No Telegram found"], f"{link('https://dplegal.ru')} — footer says © 2015, no cases or prices", "Budget not confirmed", "Site with practices, cases and an enquiry form"),
]

# name in list, real name / what it is, contact found, website reality, verdict (G/S/N), comment
OTHER = [
    ("Kolokol", "Колокол — one coffee shop, St Petersburg", ["WhatsApp wa.me/79992442002", "No Telegram or VK found"], "Automatic Yandex page only — label correct", "S", "One outlet; a menu page at most"),
    ("Budem znakomy", "Будем знакомы — two coffee shops, St Petersburg", [tg("budemznakomycoffee", "channel, 491")], "No site — label correct", "S", "Small, no sign of budget"),
    ("Tire Shop, 7 Stalevarov St", "Шиномонтаж in a garage block (ГСК Ласточка), Moscow", ["Phone only"], "No site — label correct", "N", "No online presence, no budget"),
    ("A.Giza", "А.Гиза browstudio — two studios, Kazan", [tg("albinagiza", "founder"), mail("info@albinagiza.ru")], "Unfinished site returning an error — label correct", "S", "Landing with courses; in my reserve list"),
    ("Coffee Dream", "Chain of five coffee shops, Tatarstan", [tg("coffeedream1", "channel, 2,110"), mail("coffeedreamkazan@yandex.ru")], "Automatic 2GIS stub — label correct", "G", "Listed as a single shop, actually a chain; in my main list"),
    ("2 Atmosfery", "2 Атмосферы — one tire shop, Samara", [f"VK {link('https://vk.ru/2atmo')}"], "No site — label correct", "N", "Phone-booking business"),
    ("Auto Service on Solnechnaya", "Автосервис на Солнечной, Samara", ["Phone only"], "Automatic 2GIS stub — label correct", "S", "Ownership unclear (also listed as АвтоОкей)"),
    ("Pecheneg", "Печенег — 24-hour shawarma point, Moscow (not a bakery)", ["WhatsApp only"], "Automatic Yandex page — label correct", "N", "Low-ticket fast food sold through aggregators"),
    ("Pro-shina", "Pro-шина — two tire shops, Yekaterinburg", [mail("performance1997@gmail.com")], "Automatic Yandex page — label correct", "S", "Landing with booking at most"),
    ("Loz tattoo", "Loz Tattoo — studio, St Petersburg", ["WhatsApp wa.me/79052777599", f"VK {link('https://vk.com/club228760293')}"], "Template card on a free builder — label correct", "S", "One artist's studio"),
    ("Nogti, a ne kogti", "Ногти, а не когти — one nail studio, Yekaterinburg", [tg("nogti_a_ne_kogti_2020", "channel, 285"), "WhatsApp wa.me/79630439013"], "Label wrong: there is no site, only a booking page", "S", "Runs on Dikidi booking"),
    ("Petya i volk", "Петя и Волк — two hostels, St Petersburg", [f"VK {link('https://vk.ru/peter_wolf')}"], "Label wrong: it has an official site with booking (last updated 2023)", "S", "A refresh, not a new site"),
    ("Piratus", "Пиратус — chain of play centres, Moscow", [f"VK {link('https://vk.ru/piratus_family_park')}"], "Label partly right: the chain has its own domain", "N", "The phone belongs to a closed branch; the rating belongs to another"),
    ("Brutal", "Brutal — one barbershop, Samara", ["Phone only"], "Free Tilda subdomain; could not be opened", "S", "Runs on Dikidi booking"),
    ("Round", "Round — one barbershop, Kazan", ["WhatsApp wa.me/79172816289", f"VK {link('https://vk.ru/round_kazan')}"], "Template card on a free builder — label roughly correct", "S", "Books through VK"),
]

FIT = {"A": ("Contact first", "a"), "B": ("Worth a try", "b"), "C": ("Low priority", "c")}
VERDICT = {"G": ("Good fit", "a"), "S": ("Small job only", "b"), "N": ("Not a fit", "c")}
counter = [0]


def card(d):
    counter[0] += 1
    label, cls = FIT[d["fit"]]
    rows = [("1", "Who", d["who"]), ("2", "Contact", " &nbsp;·&nbsp; ".join(d["contact"])),
            ("3", "Website and its state", d["site"]), ("4", "Why chosen", d["why"]), ("5", "What they need", d["need"])]
    body = "".join(f"<tr><th><span class='k'>{n}</span>{t}</th><td>{v}</td></tr>" for n, t, v in rows)
    return (f"<section class='card'><header><span class='num'>{counter[0]}</span><h3>{d['name']}"
            f"<span class='city'>{d['city']}</span></h3><span class='badge {cls}'>{label}</span></header>"
            f"<table>{body}</table></section>")


def reserve_table():
    head = "<tr><th>1 Who</th><th>2 Contact</th><th>3 Website and its state</th><th>4 Why</th><th>5 What they need</th></tr>"
    rows = "".join(f"<tr><td>{w}</td><td>{'<br>'.join(c)}</td><td>{s}</td><td>{y}</td><td>{n}</td></tr>" for w, c, s, y, n in RESERVE)
    return f"<table class='grid'>{head}{rows}</table>"


def other_table():
    head = "<tr><th>In their list</th><th>What it really is</th><th>Contacts I found</th><th>Website claim</th><th>Verdict</th></tr>"
    rows = ""
    for n, real, c, s, v, note in OTHER:
        label, cls = VERDICT[v]
        rows += (f"<tr><td>{n}</td><td>{real}</td><td>{'<br>'.join(c)}</td><td>{s}</td>"
                 f"<td><span class='badge {cls}'>{label}</span><br><span class='n'>{note}</span></td></tr>")
    return f"<table class='grid'>{head}{rows}</table>"


CSS = """
@page { size: A4; margin: 13mm 12mm 14mm; }
* { box-sizing: border-box; }
body { font-family: 'DejaVu Sans', sans-serif; font-size: 8.6pt; line-height: 1.42; color: #1c2430; margin: 0; }
h1 { font-size: 19pt; margin: 0 0 2mm; letter-spacing: -0.2pt; }
h2 { font-size: 12.5pt; margin: 7mm 0 2.5mm; padding-bottom: 1.2mm; border-bottom: 1.4pt solid #1c2430; break-after: avoid; }
p { margin: 0 0 2mm; }
a { color: #1a56a8; text-decoration: none; }
.lead { font-size: 9.2pt; color: #3a4656; }
.n { color: #6a7585; }
.box { background: #f3f5f8; border-radius: 2mm; padding: 3mm 4mm; margin: 3mm 0; }
.box ul { margin: 1mm 0 0; padding-left: 4.5mm; } .box li { margin-bottom: 1mm; }
.card { border: 0.8pt solid #c9d0da; border-radius: 2mm; margin: 0 0 3.2mm; break-inside: avoid; overflow: hidden; }
.card header { display: flex; align-items: center; gap: 2.5mm; background: #1c2430; color: #fff; padding: 1.8mm 3mm; }
.card h3 { font-size: 10.5pt; margin: 0; flex: 1; }
.city { font-weight: normal; font-size: 8.6pt; opacity: .8; margin-left: 2.5mm; }
.num { font-weight: bold; font-size: 10pt; background: #fff; color: #1c2430; border-radius: 50%; width: 6mm; height: 6mm; display: inline-flex; align-items: center; justify-content: center; }
.badge { font-size: 7.4pt; font-weight: bold; padding: 0.7mm 2.2mm; border-radius: 3mm; white-space: nowrap; }
.badge.a { background: #cdeed6; color: #0f5a26; } .badge.b { background: #fdeebf; color: #6b4a00; } .badge.c { background: #e3e6eb; color: #4a5361; }
.card table { width: 100%; border-collapse: collapse; }
.card th { width: 34mm; text-align: left; vertical-align: top; font-weight: bold; background: #f3f5f8; padding: 1.5mm 2.5mm; border-top: 0.6pt solid #dde2e9; }
.card td { padding: 1.5mm 3mm; border-top: 0.6pt solid #dde2e9; vertical-align: top; overflow-wrap: anywhere; }
.card tr:first-child th, .card tr:first-child td { border-top: 0; }
.k { display: inline-block; width: 4.2mm; color: #1a56a8; }
.grid { width: 100%; border-collapse: collapse; font-size: 7.7pt; table-layout: fixed; }
.grid th { background: #1c2430; color: #fff; text-align: left; padding: 1.5mm 2mm; }
.grid td { border: 0.6pt solid #d3d9e1; padding: 1.5mm 2mm; vertical-align: top; overflow-wrap: anywhere; }
.grid tr { break-inside: avoid; }
.keep { break-inside: avoid; }
.grid th:nth-child(2), .grid td:nth-child(2) { width: 25%; }
.grid tr:nth-child(odd) td { background: #f8f9fb; }
"""

parts = [f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Client database — verified leads</title><style>{CSS}</style></head><body>
<h1>Client database — verified leads</h1>
<p class="lead">Compiled 26 November 2026 for a web and app studio based in Russia. {len(PRIORITY) + len(BIG) + len(KZ)} full leads, {len(RESERVE)} reserve leads, and a check of the 15 prospects from <i>Client_Database_Summary_EN.pdf</i>.</p>
<div class="box"><b>How to read this</b><ul>
<li>Each block has the same five parts: 1 who, 2 contact, 3 website and its state, 4 why chosen, 5 what they need.</li>
<li><b>Telegram “account”</b> means a personal or manager account you can message directly. <b>“Channel”</b> is a public feed: you cannot write to it, so use it to confirm the business is active and send the proposal to the email or phone next to it (most of these mobile numbers are also on Telegram or WhatsApp).</li>
<li>Websites were checked by loading their code on 26 November 2026, not by eye in a browser. Every Telegram handle was opened and its title matched to the business.</li>
<li>Revenue comes from the Saby registry (one source) unless stated. “Not found” means I looked and found nothing — it is not a negative signal by itself.</li>
<li>Contacts are the ones the businesses publish themselves. Director names come from registries or press.</li></ul></div>
<h2>A. Small and boutique businesses — Russia</h2>"""]
parts += [card(d) for d in PRIORITY]
parts.append("<h2>B. Bigger clients — manufacturers</h2><p class='lead'>Larger budgets and longer decisions. Email is the working channel here; Telegram channels exist for two of the four.</p>")
parts[-1] = "<div class=\"keep\">" + parts[-1] + card(BIG[0]) + "</div>"
parts += [card(d) for d in BIG[1:]]
parts.append("<h2>C. Kazakhstan</h2><p class='lead'>Business here runs on WhatsApp and Instagram rather than Telegram. Contracts in rubles or tenge are simpler to get paid on than dollar contracts.</p>")
parts[-1] = "<div class=\"keep\">" + parts[-1] + card(KZ[0]) + "</div>"
parts += [card(d) for d in KZ[1:]]
parts.append("<h2>D. Reserve leads</h2><p class='lead'>Checked and real, but either the current site is acceptable, the budget is unproven, or the job is small.</p>" + reserve_table())
parts.append("""<h2>E. Check of the other assistant's list</h2>
<div class="box"><b>Verdict: mostly not suitable for a studio selling sites from about 60,000 ₽.</b><ul>
<li><b>What is right:</b> all 15 businesses exist and the phone numbers match their map listings.</li>
<li><b>What is missing:</b> no Telegram, VK or email for any entry, no owner, no evidence of ability to pay. Review count measures foot traffic, not budget.</li>
<li><b>What is wrong:</b> three website labels (Петя и Волк has an official site with booking; Ногти, а не когти has no site at all; Пиратус mixes a closed branch's phone with another branch's rating), Coffee Dream is a five-outlet chain rather than one shop, and “Pecheneg” is a shawarma point, not a bakery.</li>
<li><b>Who they are:</b> tire shops, barbershops, single coffee shops and nail studios that live on map listings and free booking services. Result: 1 good fit, 10 small jobs (a landing or booking page), 4 not worth contacting.</li>
<li>The PDF shows only the top 15 of its 104 entries, so the other 89 could not be checked.</li></ul></div>""" + other_table())
parts.append("</body></html>")

html_path = os.path.join(HERE, "Client_Database_Verified.html")
pdf_path = os.path.join(HERE, "Client_Database_Verified.pdf")
with open(html_path, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_path}", "file://" + html_path], check=True, capture_output=True)
print(pdf_path, os.path.getsize(pdf_path))

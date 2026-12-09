#!/usr/bin/env python3
"""
Builds 12 Distinct, ThemeForest-Caliber Industry Web Demos + Hubs + Outreach
Uses 4 completely different layout architectures so every industry looks bespoke:
  - Architecture A ('editorial'): Full-bleed luxury editorial + interactive Menu/Treatment/Suite selector & instant booking
  - Architecture B ('bento'): Dark Bento Grid + live SVG telemetry/schedule & interactive table
  - Architecture C ('commerce'): Lookbook Storefront + live variant picker & slide-out Bag/Garage drawer
  - Architecture D ('architectural'): Swiss Executive Grid + interactive filterable portfolio/cases & multi-step consultation
"""

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GKM_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "gkm_engineering_hub", "docs", "web-tasarim"))

PHOTOS = {
    "corp": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1200&q=80",
    "watch": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80",
    "leather": "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?auto=format&fit=crop&w=900&q=80",
    "audio": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=900&q=80",
    "saas": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80",
    "medical": "https://images.unsplash.com/photo-1629909613654-28e377c37b09?auto=format&fit=crop&w=1200&q=80",
    "medical2": "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?auto=format&fit=crop&w=900&q=80",
    "estate": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1200&q=80",
    "estate2": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=900&q=80",
    "estate3": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=900&q=80",
    "food": "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1200&q=80",
    "food2": "https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=900&q=80",
    "food3": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?auto=format&fit=crop&w=900&q=80",
    "law": "https://images.unsplash.com/photo-1589829545856-d10d557cf95f?auto=format&fit=crop&w=1200&q=80",
    "hotel": "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=1200&q=80",
    "fitness": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=1200&q=80",
    "auto": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1200&q=80",
    "factory": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?auto=format&fit=crop&w=1200&q=80",
    "beauty": "https://images.unsplash.com/photo-1570172619644-dfd03ed5d881?auto=format&fit=crop&w=1200&q=80",
    "beauty2": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=900&q=80",
}

INDUSTRIES = [
    {
        "slug": "corporate-business.html", "arch": "architectural", "cat": "business",
        "photo": PHOTOS["corp"], "bg": "#0b1120", "surface": "#111827", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#d4af37", "btn_text": "#0b1120",
        "en": {
            "brand": "AETHERIS GLOBAL", "tag": "Corporate & B2B Consulting", "price": "$490",
            "title": "Precision Strategy for Global Market Leaders.",
            "sub": "We architect resilient supply chains, AI workflows, and cross-border expansion frameworks.",
            "cta": "Book Strategy Call",
            "items": [
                ("Digital Transformation", "Modernize legacy ERP & deploy executive BI dashboards.", "$4.2M Avg Impact", PHOTOS["saas"]),
                ("Global Supply Chain", "Eliminate bottlenecks across 18 trade corridors.", "27% Faster Lead Time", PHOTOS["factory"]),
                ("Cross-Border M&A", "Commercial due diligence & post-merger integration.", "$890M Closed", PHOTOS["corp"]),
            ]
        },
        "tr": {
            "brand": "AETHERIS DANIŞMANLIK", "tag": "Kurumsal & B2B Danışmanlık", "price": "14.900 TL",
            "title": "Küresel Pazar Liderleri İçin Stratejik Mühendislik.",
            "sub": "İşletmeniz için yüksek dönüşümlü kurumsal kimlik, dijital dönüşüm ve B2B büyüme altyapıları kuruyoruz.",
            "cta": "Strateji Görüşmesi Planla",
            "items": [
                ("Dijital Dönüşüm", "Eski iş süreçlerini bulut tabanlı yönetim panellerine taşıyın.", "%38 Verimlilik", PHOTOS["saas"]),
                ("Tedarik & Operasyon", "Üretim ve lojistik hatlarında anlık veri takibi.", "7/24 İzleme", PHOTOS["factory"]),
                ("Kurumsal İhracat", "Çok dilli, yüksek güven veren küresel web mimarisi.", "140+ Referans", PHOTOS["corp"]),
            ]
        }
    },
    {
        "slug": "ecommerce-store.html", "arch": "commerce", "cat": "ecommerce",
        "photo": PHOTOS["watch"], "bg": "#faf8f5", "surface": "#ffffff", "text": "#181615", "muted": "#6b6560", "accent": "#b86b43", "btn_text": "#ffffff",
        "en": {
            "brand": "VÉLOURA ATELIER", "tag": "Luxury E-Commerce Storefront", "price": "$1,290",
            "title": "Crafted Objects for Modern Living.",
            "sub": "Editorial luxury retail storefront engineered for high Average Order Value and instant checkout.",
            "cta": "Shop Collection",
            "items": [
                ("Chronograph No. 04", "Sapphire crystal & Italian calfskin.", 340, PHOTOS["watch"]),
                ("Milano Weekender Tote", "Full-grain vegetable-tanned leather.", 290, PHOTOS["leather"]),
                ("Studio Reference ANC", "Acoustic aluminum, 45h battery.", 420, PHOTOS["audio"]),
            ]
        },
        "tr": {
            "brand": "VÉLOURA ATELIER", "tag": "Lüks E-Ticaret Mağazası", "price": "24.900 TL",
            "title": "Modern Yaşam İçin Zamansız Tasarımlar.",
            "sub": "Yüksek sepet ortalaması, hızlı mobil ödeme ve canlı stok yönetimi için tasarlanmış mağaza vitrini.",
            "cta": "Koleksiyonu İncele",
            "items": [
                ("Kronograf Seri 04", "Safir cam & el işçiliği deri kayış.", 8900, PHOTOS["watch"]),
                ("Milano Deri Çanta", "Birinci sınıf hakiki dana derisi.", 7400, PHOTOS["leather"]),
                ("Studio Referans Kulaklık", "Aktif gürültü engelleme, 45 saat.", 11200, PHOTOS["audio"]),
            ]
        }
    },
    {
        "slug": "admin-dashboard.html", "arch": "bento", "cat": "ecommerce",
        "photo": PHOTOS["saas"], "bg": "#090d16", "surface": "#131c2e", "text": "#f1f5f9", "muted": "#94a3b8", "accent": "#6366f1", "btn_text": "#ffffff",
        "en": {
            "brand": "NEXUSOPS ERP", "tag": "SaaS & Enterprise Admin Panel", "price": "$2,490",
            "title": "Real-Time Command Center for Growing Teams.",
            "sub": "Unify live orders, revenue telemetry, and role permissions in one ultra-fast dashboard.",
            "cta": "Request Custom Panel",
            "items": [
                ("#NX-8492", "Nordic Logistics AB", "$2,490", "Paid"),
                ("#NX-8491", "Vanguard Retail UK", "$1,290", "Processing"),
                ("#NX-8490", "Helios Energy GmbH", "$890", "Shipped"),
            ]
        },
        "tr": {
            "brand": "NEXUSOPS ERP", "tag": "SaaS & Kurumsal Yönetim Paneli", "price": "39.000 TL",
            "title": "İşletmeniz İçin Tek Merkezden Tam Kontrol.",
            "sub": "Sipariş takibi, cari hesap, stok yönetimi ve canlı ciro grafiklerini tek panelde yönetin.",
            "cta": "Özel Panel Talep Et",
            "items": [
                ("#NX-8492", "Anadolu Lojistik A.Ş.", "39.000 TL", "Ödendi"),
                ("#NX-8491", "Vanguard Perakende", "24.900 TL", "Hazırlanıyor"),
                ("#NX-8490", "Helios Enerji Ltd.", "15.900 TL", "Kargoda"),
            ]
        }
    },
    {
        "slug": "medical-clinic.html", "arch": "architectural", "cat": "lifestyle",
        "photo": PHOTOS["medical"], "bg": "#f8fafc", "surface": "#ffffff", "text": "#0f172a", "muted": "#475569", "accent": "#0d9488", "btn_text": "#ffffff",
        "en": {
            "brand": "AURADENT CLINIC", "tag": "Medical & Dental Aesthetics", "price": "$590",
            "title": "Precision Care Meets Modern Comfort.",
            "sub": "Built for dental & aesthetic clinics to convert local and international health-tourism patients.",
            "cta": "Book Consultation",
            "items": [
                ("Digital Smile Design", "3D intraoral scanning & natural porcelain veneers.", "15 Min Scan", PHOTOS["medical"]),
                ("Guided Implantology", "Swiss titanium implants with painless protocols.", "Lifetime Warranty", PHOTOS["medical2"]),
                ("VIP Health Tourism", "Airport transfer & 5-star hotel coordination.", "24/7 Concierge", PHOTOS["hotel"]),
            ]
        },
        "tr": {
            "brand": "AURADENT KLİNİK", "tag": "Diş & Estetik Sağlık Kliniği", "price": "14.900 TL",
            "title": "Sağlığınız ve Gülüşünüz İçin Modern Dokunuş.",
            "sub": "Diş poliklinikleri ve estetik merkezleri için online randevulu, güven veren kurumsal web tasarımı.",
            "cta": "Online Randevu Al",
            "items": [
                ("Dijital Gülüş Tasarımı", "3 boyutlu tarama ile doğal zirkonyum ve lamina.", "15 Dk Tarama", PHOTOS["medical"]),
                ("İmplant & Cerrahi", "Ağrısız dijital kılavuzlu implant uygulamaları.", "Uzman Hekim", PHOTOS["medical2"]),
                ("Sağlık Turizmi", "Çok dilli hasta karşılama ve VIP transfer.", "7/24 Destek", PHOTOS["hotel"]),
            ]
        }
    },
    {
        "slug": "real-estate.html", "arch": "architectural", "cat": "business",
        "photo": PHOTOS["estate"], "bg": "#111315", "surface": "#1a1d21", "text": "#f5f2eb", "muted": "#a19c94", "accent": "#c8a97e", "btn_text": "#111315",
        "en": {
            "brand": "VANGUARD ESTATES", "tag": "Luxury Real Estate & Architecture", "price": "$690",
            "title": "Architectural Residences & Private Villas.",
            "sub": "Showcase high-ticket developments, interactive floor specs, and rental yields.",
            "cta": "Schedule Viewing",
            "items": [
                ("The Horizon Villa", "5 Bed • Infinity Saltwater Pool • Smart Home", "$2,800,000", PHOTOS["estate"]),
                ("Skyline Penthouse", "Panoramic city views & private elevator terrace", "$1,900,000", PHOTOS["estate2"]),
                ("Nordic Loft Residence", "Minimalist oak interiors & thermal glass", "$940,000", PHOTOS["estate3"]),
            ]
        },
        "tr": {
            "brand": "VANGUARD GAYRİMENKUL", "tag": "Lüks Emlak & İnşaat Projeleri", "price": "16.500 TL",
            "title": "Seçkin Yaşam Alanları ve Yüksek Yatırım Değeri.",
            "sub": "İnşaat firmaları, konut projeleri ve lüks gayrimenkul ofisleri için portföy vitrini.",
            "cta": "Özel Sunum Talep Et",
            "items": [
                ("Horizon Deniz Villası", "5+1 • Müstakil Sonsuzluk Havuzu • Akıllı Ev", "48.000.000 TL", PHOTOS["estate"]),
                ("Skyline Rezidans Katı", "Panoramik şehir manzarası & özel asansör", "32.500.000 TL", PHOTOS["estate2"]),
                ("Minimalist Bahçe Dubleks", "Doğal ahşap mimari & yerden ısıtma", "19.800.000 TL", PHOTOS["estate3"]),
            ]
        }
    },
    {
        "slug": "restaurant-bistro.html", "arch": "editorial", "cat": "lifestyle",
        "photo": PHOTOS["food"], "bg": "#160c0f", "surface": "#231418", "text": "#fbf7f0", "muted": "#cbbcb6", "accent": "#e0a96d", "btn_text": "#160c0f",
        "en": {
            "brand": "L'OSTERIA AURELIA", "tag": "Fine Dining & Boutique Cafe", "price": "$490",
            "title": "Fire, Heritage & Seasonal Gastronomy.",
            "sub": "Interactive tasting menu, curated cellar pairings, and instant table reservations.",
            "cta": "Reserve a Table",
            "items": [
                ("45-Day Dry-Aged Ribeye", "Mains", "$54", "Olive wood embers & black truffle jus"),
                ("Burrata & Heirloom Fig", "Starters", "$24", "Aged Modena balsamic & toasted sourdough"),
                ("Artisanal Espresso & Tart", "Cafe", "$16", "Single-origin roast & warm hazelnut praline"),
            ]
        },
        "tr": {
            "brand": "AURELIA RESTORAN", "tag": "Restoran, Kafe & QR Menü", "price": "12.900 TL",
            "title": "Odun Ateşinde Lezzet ve Modern Gastronomi.",
            "sub": "Etkileşimli dijital QR menü, şefin imza tabakları ve anında masa rezervasyonu.",
            "cta": "Masa Rezervasyonu",
            "items": [
                ("45 Gün Dinlendirilmiş Antrikot", "Ana Yemek", "1.450 TL", "Meşe odunu közünde & trüf soslu"),
                ("Trüflü Burrata & İncir", "Başlangıç", "620 TL", "Özel zeytinyağı ve ekşi maya kıtırları"),
                ("Artizan Kahve & Tart", "Kafe", "340 TL", "Üçüncü nesil nitelikli çekirdek ve pralin"),
            ]
        }
    },
    {
        "slug": "law-firm.html", "arch": "architectural", "cat": "business",
        "photo": PHOTOS["law"], "bg": "#0c1118", "surface": "#151d29", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#c9a24d", "btn_text": "#0c1118",
        "en": {
            "brand": "STERLING & VANCE LLP", "tag": "Law Firm & Legal Advisory", "price": "$540",
            "title": "Decisive Counsel for Complex Litigation.",
            "sub": "Authoritative digital presence for law firms and corporate attorneys to earn instant trust.",
            "cta": "Request Case Review",
            "items": [
                ("Corporate & Commercial", "Cross-border contracts, M&A, and IP defense.", "94% Success", PHOTOS["law"]),
                ("Real Estate Arbitration", "Commercial leases, zoning, and disputes.", "$680M Protected", PHOTOS["corp"]),
                ("Private Wealth & Tax", "Asset protection & executive compliance.", "25+ Yrs Exp.", PHOTOS["estate2"]),
            ]
        },
        "tr": {
            "brand": "KAYA & DEMİR HUKUK", "tag": "Hukuk Bürosu & Avukatlık", "price": "13.900 TL",
            "title": "Karmaşık Davalarda Kararlı ve Güvenilir Temsil.",
            "sub": "Avukatlık büroları ve hukuk danışmanları için prestijli, KVKK uyumlu randevu sistemi.",
            "cta": "Ön Görüşme Talep Et",
            "items": [
                ("Ticaret & Şirketler Hukuku", "Sözleşmeler, birleşme ve ticari alacak takibi.", "%94 Başarı", PHOTOS["law"]),
                ("Gayrimenkul & İnşaat", "Kat karşılığı sözleşmeler ve tapu davaları.", "20+ Yıl Tecrübe", PHOTOS["corp"]),
                ("İş & KVKK Danışmanlığı", "Kurumsal uyum ve arabuluculuk süreçleri.", "7/24 Destek", PHOTOS["estate2"]),
            ]
        }
    },
    {
        "slug": "boutique-hotel.html", "arch": "editorial", "cat": "lifestyle",
        "photo": PHOTOS["hotel"], "bg": "#faf6f0", "surface": "#ffffff", "text": "#0c2340", "muted": "#5b6d82", "accent": "#0284c7", "btn_text": "#ffffff",
        "en": {
            "brand": "AZUREA COVE RESORT", "tag": "Boutique Hotel & Hospitality", "price": "$790",
            "title": "Sanctuary Above the Mediterranean.",
            "sub": "Commission-free direct booking engine turning visitors into direct suite reservations.",
            "cta": "Reserve Suite",
            "items": [
                ("Cliffside Infinity Suite", "Suites", "$420/nt", "Private heated plunge pool & butler service"),
                ("Aegean Wellness Hammam", "Spa", "$140", "90-min organic botanical ritual & steam"),
                ("Private Yacht Charter", "Experiences", "$890", "Full-day sunset cruise with onboard chef"),
            ]
        },
        "tr": {
            "brand": "AZUREA BUTİK OTEL", "tag": "Otel, Villa & Turizm Tesisi", "price": "17.900 TL",
            "title": "Ege Kıyılarında Huzurlu ve Seçkin Bir Kaçış.",
            "sub": "Aracı sitelere %20 komisyon ödemeden doğrudan sıfır komisyonlu rezervasyon alın.",
            "cta": "Rezervasyon Yap",
            "items": [
                ("Deniz Manzaralı Süit", "Odalar", "8.500 TL/Gece", "Özel ısıtmalı havuz & serpme kahvaltı dahil"),
                ("Ege Spa & Hamam", "Spa", "3.200 TL", "90 dk aromaterapi ve geleneksel kese köpük"),
                ("Özel Tekne Turu", "Deneyim", "18.500 TL", "Gün batımı koy turu ve akşam yemeği"),
            ]
        }
    },
    {
        "slug": "fitness-wellness.html", "arch": "bento", "cat": "lifestyle",
        "photo": PHOTOS["fitness"], "bg": "#09090b", "surface": "#141418", "text": "#fafafa", "muted": "#a1a1aa", "accent": "#a3e635", "btn_text": "#09090b",
        "en": {
            "brand": "KINETIX LAB", "tag": "Fitness Studio & Athletic Club", "price": "$490",
            "title": "Train Smarter. Perform Beyond Limits.",
            "sub": "High-energy membership platform with live class schedules and trial pass booking.",
            "cta": "Claim Trial Pass",
            "items": [
                ("07:00 AM", "Metabolic HIIT Circuit", "Coach Alex", "4 Spots Left"),
                ("12:30 PM", "Reformer Pilates Core", "Coach Elena", "Open"),
                ("06:30 PM", "Olympic Strength Lab", "Coach Marcus", "2 Spots Left"),
            ]
        },
        "tr": {
            "brand": "KINETIX FITNESS LAB", "tag": "Spor Salonu & Pilates Stüdyosu", "price": "12.900 TL",
            "title": "Sınırlarını Zorla. Gücünü Yeniden Keşfet.",
            "sub": "Spor salonları ve reformer pilates stüdyoları için canlı ders programlı üye kazanım sitesi.",
            "cta": "Ücretsiz Deneme Al",
            "items": [
                ("07:30", "Fonksiyonel HIIT Parkur", "Antrenör Mert", "4 Kontenjan"),
                ("12:30", "Reformer Pilates Duruş", "Eğitmen Selin", "Müsait"),
                ("19:00", "Olimpik Güç & Kondisyon", "Antrenör Can", "2 Kontenjan"),
            ]
        }
    },
    {
        "slug": "automotive-luxury.html", "arch": "commerce", "cat": "business",
        "photo": PHOTOS["auto"], "bg": "#0b0c0e", "surface": "#15171c", "text": "#f8fafc", "muted": "#9ca3af", "accent": "#ef4444", "btn_text": "#ffffff",
        "en": {
            "brand": "APEX MOTORS & DETAIL", "tag": "Automotive Showroom & Detailing", "price": "$590",
            "title": "Curated Performance & Ceramic Protection.",
            "sub": "Built for luxury car dealerships and PPF studios to showcase inventory and book bays.",
            "cta": "Book Service",
            "items": [
                ("Full Body Self-Healing PPF", "10-year warranty laser-cut TPU film.", 3200, PHOTOS["auto"]),
                ("9H Ceramic Shield Package", "3-stage paint correction + hydrophobic coat.", 1150, PHOTOS["factory"]),
                ("Interior Leather & Ozone", "Deep matte conditioning & cabin sterilize.", 450, PHOTOS["leather"]),
            ]
        },
        "tr": {
            "brand": "APEX OTO GALERİ & DETAIL", "tag": "Oto Galeri, PPF & Seramik Kaplama", "price": "15.900 TL",
            "title": "Kusursuz Performans ve Yüzey Koruma Sanatı.",
            "sub": "Lüks oto galeriler, PPF kaplama ve detailing stüdyoları için paket seçimli randevu sistemi.",
            "cta": "Randevu Oluştur",
            "items": [
                ("Komple TPU PPF Kaplama", "10 yıl garantili kendini yenileyen film.", 54000, PHOTOS["auto"]),
                ("9H Seramik Koruma Paketi", "3 aşamalı pasta cila & hidrofobik kaplama.", 18500, PHOTOS["factory"]),
                ("İç Deri Bakım & Ozon", "Mat deri koruma ve antibakteriyel kabin.", 6500, PHOTOS["leather"]),
            ]
        }
    },
    {
        "slug": "industrial-factory.html", "arch": "bento", "cat": "business",
        "photo": PHOTOS["factory"], "bg": "#0f172a", "surface": "#1e293b", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#f59e0b", "btn_text": "#0f172a",
        "en": {
            "brand": "TITANTECH INDUSTRIAL", "tag": "Manufacturing, Automation & Energy", "price": "$590",
            "title": "Heavy Engineering & Smart Factory Systems.",
            "sub": "Designed for OEM manufacturers and automation firms to capture high-value B2B RFQs.",
            "cta": "Request RFQ",
            "items": [
                ("LINE-01", "Siemens S7-1500 SCADA", "99.4% OEE", "Active"),
                ("LINE-02", "5-Axis CNC Cell #4", "±0.01mm", "Running"),
                ("COLD-08", "Ammonia Cascade Chillers", "-22.4°C", "Optimal"),
            ]
        },
        "tr": {
            "brand": "TITANTECH ENDÜSTRİ", "tag": "Fabrika, Otomasyon & Makine İmalatı", "price": "15.900 TL",
            "title": "Akıllı Fabrika Sistemleri ve Ağır Mühendislik.",
            "sub": "Makine imalatçıları, elektrik pano ve otomasyon firmaları için canlı B2B teklif altyapısı.",
            "cta": "Teknik Teklif İste",
            "items": [
                ("HAT-01", "Siemens S7-1500 SCADA", "%99.4 OEE", "Aktif"),
                ("HAT-02", "5 Eksen CNC Hücresi", "±0.01mm", "Çalışıyor"),
                ("SOĞUK-08", "Soğuk Hava Kaskad Pano", "-22.4°C", "Stabil"),
            ]
        }
    },
    {
        "slug": "beauty-skincare.html", "arch": "editorial", "cat": "lifestyle",
        "photo": PHOTOS["beauty"], "photo2": PHOTOS["beauty2"], "bg": "#faf6f3", "surface": "#ffffff", "text": "#1f1b1a", "muted": "#726763", "accent": "#9e5a47", "btn_text": "#ffffff",
        "en": {
            "brand": "LUMIÈRE ATELIER", "tag": "Beauty Salon & Skincare Studio", "price": "$490",
            "title": "Radiant Rituals Rooted in Pure Science.",
            "sub": "A serene dermatological sanctuary combining clinical HydraFacial protocols, lymphatic sculpting, and bespoke bridal artistry.",
            "cta": "Book Your Ritual",
            "items": [
                ("Glass Skin HydraFacial", "Facial", "$160", "60 min • Deep enzymatic glow, vortex extraction & peptide infusion"),
                ("LED Photo-Rejuvenation Therapy", "Facial", "$140", "45 min • Medical-grade red & near-infrared collagen stimulation"),
                ("Sculpting Buccal Massage", "Wellness", "$195", "75 min • Intra-oral myofascial release & natural contour lift"),
                ("Aromatic Cryo Lymphatic Ritual", "Wellness", "$175", "60 min • Sub-zero cryo globes for instant depuffing & radiance"),
                ("Barrier Repair Microneedling", "Clinical", "$280", "75 min • Precision dermal renewal with hyaluronic growth factors"),
                ("Bridal Luminosity Prep", "Bridal", "$320", "120 min • Custom 3-step glass-skin prep + editorial bridal makeup"),
            ]
        },
        "tr": {
            "brand": "LUMIÈRE GÜZELLİK", "tag": "Güzellik Merkezi & Cilt Bakımı", "price": "12.900 TL",
            "title": "Bilim ve Doğanın Işıltılı Buluşması.",
            "sub": "Medikal HydraFacial protokolleri, lenfatik yüz heykeltıraş masajı ve kişiye özel gelin hazırlığını bir araya getiren lüks cilt bakım kliniği.",
            "cta": "Randevu Oluştur",
            "items": [
                ("Medikal HydraFacial Bakım", "Cilt Bakımı", "2.400 TL", "60 dk • Derin gözenek vakumu, enzim peeling & peptit serum infüzyonu"),
                ("LED Kolajen Yenileme Terapisi", "Cilt Bakımı", "1.950 TL", "45 dk • Medikal kırmızı ışık ile ince kırışıklık & leke protokolü"),
                ("Lenfatik Yüz Heykeltıraş", "Wellness", "2.900 TL", "75 dk • Ödem atıcı kontur masajı ve doğal lifting etkisi"),
                ("Kriyoterapi Işıltı Ritüeli", "Wellness", "2.500 TL", "60 dk • Soğuk terapi küreleriyle anında sıkılaşma ve canlılık"),
                ("Bariyer Onarıcı Dermapen", "Klinik", "3.800 TL", "75 dk • Hyaluronik asit ve büyüme faktörlü hücresel yenilenme"),
                ("Gelin Işıltı Protokolü", "Gelin", "5.800 TL", "120 dk • 3 aşamalı porselen cilt hazırlığı & profesyonel gelin makyajı"),
            ]
        }
    }
]


def seo_meta_tags(title, desc, kw, url, img):
    return f"""<title>{title}</title>
<meta name="description" content="{desc}"/>
<meta name="keywords" content="{kw}"/>
<link rel="canonical" href="{url}"/>
<meta property="og:title" content="{title}"/>
<meta property="og:description" content="{desc}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="{img}"/>
<meta property="og:type" content="website"/>"""


def demo_seo(ind, lang):
    d = ind[lang]
    is_tr = (lang == "tr")
    base = "https://muhendislik.gkmelektrik.com/web-tasarim/demos/" if is_tr else "https://gokmen-54.github.io/wildlight-backdrops/web-studio/demos/"
    kw = f"{d['tag']}, {d['brand']}, sakarya web tasarım, kurumsal web sitesi, e-ticaret, ai otomasyon" if is_tr else f"{d['tag']}, {d['brand']}, custom website template, ai workflow automation, e-commerce ui, saas dashboard"
    return seo_meta_tags(f"{d['brand']} | {d['tag']}", d["sub"], kw, base + ind["slug"], ind["photo"])


def demo_topbar(ind, lang):
    d = ind[lang]
    is_tr = (lang == "tr")
    back = "← Tüm Demolar (12)" if is_tr else "← All 12 Demos"
    wa_msg = f"Merhaba! {d['brand']} ({d['tag']}) demosunu inceledim, benzer bir site yaptırmak istiyorum." if is_tr else f"Hello! I reviewed the {d['brand']} ({d['tag']}) demo and want a similar custom website."
    wa = f"https://wa.me/905377029954?text={wa_msg.replace(' ', '%20')}"
    order = f"Benzerini Yaptır ({d['price']})" if is_tr else f"Order Similar ({d['price']})"
    return f"""
  <div style="background:#070a12; color:#f8fafc; padding:10px 24px; display:flex; justify-content:space-between; align-items:center; font-size:12.5px; border-bottom:1px solid rgba(255,255,255,0.12); position:sticky; top:0; z-index:1000; gap:10px; flex-wrap:wrap;">
    <a href="../index.html" style="color:#38bdf8; text-decoration:none; font-weight:700;">{back}</a>
    <span style="color:#94a3b8;">{'MİMARİ' if is_tr else 'LAYOUT'}: <strong style="color:#fff;">{ind['arch'].upper()} • {d['tag']}</strong></span>
    <a href="{wa}" target="_blank" style="background:{ind['accent']}; color:{ind['btn_text']}; padding:6px 14px; border-radius:8px; text-decoration:none; font-weight:700;">{order}</a>
  </div>"""


def demo_footer(ind, lang):
    d = ind[lang]
    is_tr = (lang == "tr")
    wa_msg = f"Merhaba! {d['brand']} ({d['tag']}) demosunu inceledim, benzer bir site yaptırmak istiyorum." if is_tr else f"Hello! I reviewed the {d['brand']} ({d['tag']}) demo and want a similar custom website."
    wa = f"https://wa.me/905377029954?text={wa_msg.replace(' ', '%20')}"
    return f"""
  <footer style="background:#070a12;color:#cbd5e1;border-top:1px solid rgba(255,255,255,0.1);padding:56px 24px 32px;margin-top:64px;">
    <div style="max-width:1200px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:36px;">
      <div>
        <div style="font-size:18px;font-weight:800;color:#fff;letter-spacing:0.6px;margin-bottom:10px;">{d['brand']}</div>
        <p style="font-size:13.5px;color:#94a3b8;line-height:1.65;">{d['sub']}</p>
      </div>
      <div>
        <div style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:{ind['accent']};margin-bottom:12px;">{'Çalışma Saatleri' if is_tr else 'Hours & Location'}</div>
        <p style="font-size:13.5px;line-height:1.8;color:#94a3b8;">{'Pzt – Cmt: 09:00 – 20:00' if is_tr else 'Mon – Sat: 09:00 AM – 08:00 PM'}<br/>{'Pazar: Kapalı (Özel Randevu)' if is_tr else 'Sunday: By Private Appointment'}<br/>{'Bağdat Cad. No: 214, İstanbul' if is_tr else '450 Mercer St, Suite 4B, New York'}</p>
      </div>
      <div>
        <div style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:{ind['accent']};margin-bottom:12px;">{'Hızlı İletişim' if is_tr else 'Direct Concierge'}</div>
        <p style="font-size:13.5px;line-height:1.8;color:#94a3b8;">+90 537 702 99 54<br/>concierge@gkmelektrik.com</p>
        <a href="{wa}" target="_blank" style="display:inline-block;margin-top:10px;background:{ind['accent']};color:{ind['btn_text']};padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:700;font-size:13px;">{'WhatsApp ile Benzerini İste' if is_tr else 'Order This Site via WhatsApp'} →</a>
      </div>
    </div>
    <div style="max-width:1200px;margin:36px auto 0;padding-top:20px;border-top:1px solid rgba(255,255,255,0.08);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12px;color:#64748b;">
      <span>© 2026 {d['brand']} — {'Canlı Tasarım Prototipi' if is_tr else 'Interactive Showcase Prototype'}</span>
      <a href="../index.html" style="color:#38bdf8;text-decoration:none;">{'← 12 Sektörlük Vitrine Dön' if is_tr else '← Back to All 12 Demos'}</a>
    </div>
  </footer>"""


def render_editorial(ind, lang):
    """Architecture A: Envato-Caliber Luxury Editorial + Brand Nav + Story + Interactive Menu + Booking + Reviews + FAQ"""
    d = ind[lang]
    is_tr = (lang == "tr")
    photo2 = ind.get("photo2", ind["photo"])
    cats = sorted(list({it[1] for it in d["items"]}))
    cat_btns = "".join([f'<button class="m-tab" onclick="filterMenu(\'{c}\', this)">{c}</button>' for c in cats])
    items_json = str([{"name": it[0], "cat": it[1], "price": it[2], "desc": it[3]} for it in d["items"]]).replace("'", '"')
    reviews = [
        ("Selin Y.", "Medikal HydraFacial", "İlk seanstan sonra cildimdeki nem ve parlaklık farkı inanılmazdı. Randevu sistemi ve klinik hijyeni kusursuz." if is_tr else "After one session my skin looked luminous for weeks. Seamless booking and five-star clinical care."),
        ("Merve K.", "Lenfatik Yüz Heykeltıraş", "Ödem ve çene hattı için düzenli geliyorum. Ortam o kadar sakin ve lüks ki kendinizi başka bir dünyada hissediyorsunuz." if is_tr else "The sculpting massage completely transformed my jawline contour. Calm, editorial atmosphere from start to finish."),
        ("Ece T.", "Gelin Işıltı Protokolü", "Düğünüm için 3 aşamalı protokol aldık, makyajım sabaha kadar porselen gibi kaldı." if is_tr else "Booked the 3-step bridal protocol and my skin photographed like glass all night long.")
    ]
    rev_cards = "".join([f"""
      <div class="rev-card">
        <div style="color:{ind['accent']};font-size:14px;letter-spacing:2px;margin-bottom:10px;">★★★★★</div>
        <p style="font-size:14.5px;color:{ind['text']};margin-bottom:16px;font-style:italic;">"{r[2]}"</p>
        <div style="font-weight:700;font-size:13.5px;">{r[0]}</div>
        <div style="font-size:12px;color:{ind['muted']};">{r[1]}</div>
      </div>""" for r in reviews])
    faqs = [
        ("Seans süresi ne kadar sürer ve iyileşme dönemi gerekir mi?" if is_tr else "How long does each session take and is there any downtime?",
         "Çoğu bakım protokolümüz 45–75 dakika sürer ve işlem sonrası sosyal hayatınıza anında dönebilirsiniz." if is_tr else "Most signature rituals take 45–75 minutes with zero downtime, leaving an immediate post-facial glow."),
        ("İlk randevudan önce cilt analizi yapılıyor mu?" if is_tr else "Do you perform a skin diagnostic before treatment?",
         "Evet, her ilk ziyaret öncesinde uzman estetisyenlerimiz 15 dakikalık dijital cilt bariyer analizi uygular." if is_tr else "Yes, every first visit begins with a complimentary 15-minute digital barrier and hydration scan."),
        ("Online randevumu ücretsiz erteleyebilir miyim?" if is_tr else "Can I reschedule my appointment online?",
         "Randevunuzdan 24 saat öncesine kadar tek tıkla tarih veya saat değişikliği yapabilirsiniz." if is_tr else "You can reschedule up to 24 hours prior to your ritual with zero cancellation fees.")
    ]
    faq_html = "".join([f"""
      <details class="faq-item">
        <summary>{q[0]}</summary>
        <p>{q[1]}</p>
      </details>""" for q in faqs])
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
{demo_seo(ind, lang)}
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"/>
<style>
  *{{box-sizing:border-box;margin:0;padding:0;}} html{{scroll-behavior:smooth;}}
  body{{font-family:'Inter',sans-serif;background:{ind['bg']};color:{ind['text']};line-height:1.65;}}
  .brand-nav{{background:{ind['surface']};border-bottom:1px solid rgba(128,128,128,0.14);padding:16px 24px;position:sticky;top:43px;z-index:900;backdrop-filter:blur(10px);}}
  .brand-nav-in{{max-width:1200px;margin:0 auto;display:flex;justify-content:space-between;align-items:center;gap:20px;}}
  .brand-logo{{font-family:'Cormorant Garamond',serif;font-size:24px;font-weight:700;letter-spacing:1.6px;color:{ind['text']};text-decoration:none;}}
  .nav-links{{display:flex;gap:24px;align-items:center;}}
  .nav-links a{{color:{ind['muted']};text-decoration:none;font-size:13.5px;font-weight:600;transition:color .2s;}}
  .nav-links a:hover{{color:{ind['accent']};}}
  .hero-full{{position:relative;min-height:80vh;display:flex;align-items:center;padding:72px 24px;background:linear-gradient(90deg,rgba(15,12,11,0.82) 0%,rgba(15,12,11,0.52) 55%,rgba(15,12,11,0.22) 100%),url('{ind['photo']}') center/cover;color:#fff;}}
  .wrap{{max-width:1200px;margin:0 auto;width:100%;}}
  .hero-grid{{display:grid;grid-template-columns:1.25fr 0.75fr;gap:40px;align-items:end;}}
  h1{{font-family:'Cormorant Garamond',serif;font-size:clamp(44px,6vw,78px);line-height:1.02;margin-bottom:18px;font-weight:600;}}
  .pill{{display:inline-block;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,0.14);border:1px solid rgba(255,255,255,0.24);backdrop-filter:blur(8px);font-size:11.5px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;margin-bottom:20px;}}
  .hero-badge{{background:rgba(255,255,255,0.12);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,0.22);border-radius:20px;padding:26px;color:#fff;}}
  .metrics-strip{{background:{ind['surface']};border-bottom:1px solid rgba(128,128,128,0.12);padding:28px 24px;}}
  .metrics-grid{{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:repeat(4,1fr);gap:24px;text-align:center;}}
  .metric-val{{font-family:'Cormorant Garamond',serif;font-size:36px;font-weight:700;color:{ind['accent']};line-height:1.1;}}
  .story-sec{{max-width:1200px;margin:0 auto;padding:84px 24px;display:grid;grid-template-columns:0.95fr 1.05fr;gap:56px;align-items:center;}}
  .story-img{{width:100%;height:480px;object-fit:cover;border-radius:24px;box-shadow:0 28px 60px rgba(0,0,0,0.12);}}
  .grid-2{{display:grid;grid-template-columns:1.15fr 0.85fr;gap:48px;padding:72px 24px;max-width:1200px;margin:0 auto;align-items:start;}}
  .m-tabs{{display:flex;gap:8px;margin-bottom:24px;flex-wrap:wrap;}}
  .m-tab{{background:{ind['surface']};color:{ind['text']};border:1px solid rgba(128,128,128,0.25);padding:9px 20px;border-radius:999px;font-weight:600;font-size:13px;cursor:pointer;transition:all .2s;}}
  .m-tab.active{{background:{ind['accent']};color:{ind['btn_text']};border-color:{ind['accent']};}}
  .menu-row{{background:{ind['surface']};border:1px solid rgba(128,128,128,0.16);border-radius:16px;padding:22px 24px;margin-bottom:14px;display:flex;justify-content:space-between;align-items:center;gap:16px;cursor:pointer;transition:all 0.2s;}}
  .menu-row:hover,.menu-row.selected{{transform:translateX(5px);border-color:{ind['accent']};box-shadow:0 12px 28px rgba(0,0,0,0.06);}}
  .book-card{{background:{ind['surface']};border:1px solid rgba(128,128,128,0.2);border-radius:24px;padding:34px;box-shadow:0 24px 55px rgba(0,0,0,0.09);position:sticky;top:116px;}}
  input,select{{width:100%;padding:12px 14px;border-radius:10px;border:1px solid rgba(128,128,128,0.28);background:transparent;color:{ind['text']};margin:6px 0 16px;font-size:14px;}}
  .btn{{width:100%;background:{ind['accent']};color:{ind['btn_text']};border:none;padding:15px;border-radius:10px;font-weight:700;font-size:14.5px;cursor:pointer;transition:opacity .2s;}}
  .btn:hover{{opacity:0.92;}}
  .toast-ok{{display:none;margin-top:14px;padding:14px;border-radius:12px;background:rgba(16,185,129,0.12);border:1px solid rgba(16,185,129,0.35);color:#065f46;font-size:13.5px;font-weight:600;}}
  .reviews-sec{{max-width:1200px;margin:0 auto;padding:64px 24px;}}
  .rev-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:24px;margin-top:32px;}}
  .rev-card{{background:{ind['surface']};border:1px solid rgba(128,128,128,0.15);border-radius:20px;padding:28px;box-shadow:0 12px 30px rgba(0,0,0,0.04);}}
  .faq-sec{{max-width:860px;margin:0 auto;padding:48px 24px 24px;}}
  .faq-item{{background:{ind['surface']};border:1px solid rgba(128,128,128,0.16);border-radius:14px;padding:18px 22px;margin-bottom:12px;}}
  .faq-item summary{{font-weight:700;font-size:15px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;}}
  .faq-item summary::after{{content:'+';font-size:20px;color:{ind['accent']};}}
  .faq-item[open] summary::after{{content:'−';}}
  .faq-item p{{margin-top:12px;font-size:14px;color:{ind['muted']};}}
  @media(max-width:860px){{.hero-grid,.story-sec,.grid-2{{grid-template-columns:1fr;}}.metrics-grid{{grid-template-columns:repeat(2,1fr);}}.nav-links{{display:none;}}.story-img{{height:320px;}}}}
</style></head><body>
{demo_topbar(ind, lang)}
<nav class="brand-nav"><div class="brand-nav-in">
  <a href="#" class="brand-logo">{d['brand']}</a>
  <div class="nav-links">
    <a href="#philosophy">{'Felsefemiz' if is_tr else 'Philosophy'}</a>
    <a href="#booking">{'Hizmetler & Fiyatlar' if is_tr else 'Treatments'}</a>
    <a href="#reviews">{'Danışan Yorumları' if is_tr else 'Reviews'}</a>
    <a href="#faq">{'S.S.S.' if is_tr else 'FAQ'}</a>
    <a href="#booking" style="background:{ind['accent']};color:{ind['btn_text']};padding:9px 18px;border-radius:8px;font-weight:700;">{d['cta']}</a>
  </div>
</div></nav>
<section class="hero-full"><div class="wrap"><div class="hero-grid">
  <div>
    <span class="pill">{d['brand']} • {d['tag']}</span>
    <h1>{d['title']}</h1>
    <p style="max-width:560px;font-size:17.5px;opacity:0.92;margin-bottom:28px;">{d['sub']}</p>
    <div style="display:flex;gap:14px;flex-wrap:wrap;">
      <a href="#booking" style="background:{ind['accent']};color:{ind['btn_text']};padding:15px 30px;border-radius:10px;text-decoration:none;font-weight:700;display:inline-block;">{d['cta']} ↓</a>
      <a href="#philosophy" style="background:rgba(255,255,255,0.14);color:#fff;border:1px solid rgba(255,255,255,0.3);padding:15px 26px;border-radius:10px;text-decoration:none;font-weight:600;">{'Protokolleri İncele' if is_tr else 'Explore Protocols'}</a>
    </div>
  </div>
  <div class="hero-badge">
    <div style="font-size:13px;color:#fde68a;font-weight:700;margin-bottom:6px;">★★★★★ 4.9 / 5.0 (480+ {'Doğrulanmış Yorum' if is_tr else 'Verified Reviews'})</div>
    <p style="font-size:14px;opacity:0.9;margin-bottom:14px;">{'Kişiye özel dermatolojik analiz ve FDA onaylı medikal cihazlarla ağrısız, anında ışıltı.' if is_tr else 'Personalized dermal diagnostics paired with medical-grade protocols for immediate radiance.'}</p>
    <div style="font-size:12px;opacity:0.78;">{'Bugün için müsait 3 randevu saati kaldı' if is_tr else '3 private suite slots available today'}</div>
  </div>
</div></div></section>
<section class="metrics-strip"><div class="metrics-grid">
  <div><div class="metric-val">12+</div><div style="font-size:13px;color:{ind['muted']};">{'Yıllık Klinik Deneyim' if is_tr else 'Years Clinical Heritage'}</div></div>
  <div><div class="metric-val">8,400+</div><div style="font-size:13px;color:{ind['muted']};">{'Mutlu Danışan Seansı' if is_tr else 'Completed Rituals'}</div></div>
  <div><div class="metric-val">100%</div><div style="font-size:13px;color:{ind['muted']};">{'Steril & Kişiye Özel' if is_tr else 'Medical-Grade Hygiene'}</div></div>
  <div><div class="metric-val">4.9★</div><div style="font-size:13px;color:{ind['muted']};">{'Google & Danışan Puanı' if is_tr else 'Client Satisfaction'}</div></div>
</div></section>
<section class="story-sec" id="philosophy">
  <img src="{photo2}" class="story-img" alt="{d['brand']}"/>
  <div>
    <span style="font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:{ind['accent']};">{'KLİNİK FELSEFEMİZ' if is_tr else 'OUR CLINICAL APPROACH'}</span>
    <h2 style="font-family:'Cormorant Garamond',serif;font-size:clamp(32px,4vw,46px);line-height:1.1;margin:12px 0 18px;">{'Her Cilt Kendi İmza Protokolünü Hak Eder.' if is_tr else 'Every Skin Deserves a Bespoke Protocol.'}</h2>
    <p style="color:{ind['muted']};margin-bottom:22px;font-size:15.5px;">{'Standart paketler yerine, cildinizin nem bariyerini ve elastikiyetini dijital cihazlarla ölçüp o günkü ihtiyacınıza göre serum ve terapi kombinasyonu hazırlıyoruz.' if is_tr else 'Instead of one-size-fits-all menus, we scan hydration and barrier health first, then blend clinical peptides and sculpting techniques tailored to your exact skin state.'}</p>
    <div style="display:grid;gap:12px;font-size:14.5px;font-weight:600;">
      <div>✓ {'Dermatolog onaylı medikal serum ve steril tek kullanımlık başlıklar' if is_tr else 'Dermatologist-tested actives & single-use sterile tips'}</div>
      <div>✓ {'İşlem öncesi 15 dk ücretsiz dijital cilt analizi' if is_tr else 'Complimentary 15-min digital skin diagnostic'}</div>
      <div>✓ {'Özel VIP bakım süitlerinde sıfır bekleme süresi' if is_tr else 'Private quiet suites with zero waiting room delays'}</div>
    </div>
  </div>
</section>
<section class="grid-2" id="booking">
  <div>
    <h2 style="font-family:'Cormorant Garamond',serif;font-size:40px;margin-bottom:8px;">{'Hizmet & Menü Seçimi' if is_tr else 'Curated Menu & Experiences'}</h2>
    <p style="color:{ind['muted']};margin-bottom:22px;font-size:14.5px;">{'Seçtiğiniz protokole tıklayarak sağdaki randevu kartına otomatik aktarın.' if is_tr else 'Click any treatment below to pre-fill the reservation panel.'}</p>
    <div class="m-tabs"><button class="m-tab active" onclick="filterMenu('all', this)">{'Tümü' if is_tr else 'All'}</button>{cat_btns}</div>
    <div id="menuList"></div>
  </div>
  <div class="book-card">
    <h3 style="font-family:'Cormorant Garamond',serif;font-size:30px;margin-bottom:6px;">{d['cta']}</h3>
    <p style="color:{ind['muted']};font-size:13.5px;margin-bottom:18px;">{'Anında onaylı online randevu • Ön ödeme gerekmez.' if is_tr else 'Instant confirmation • No upfront deposit required.'}</p>
    <label style="font-size:12px;font-weight:700;">{'Seçili Hizmet / Paket' if is_tr else 'Selected Experience'}</label>
    <input id="selItem" value="{d['items'][0][0]} ({d['items'][0][2]})" readonly />
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
      <div><label style="font-size:12px;font-weight:700;">{'Tarih' if is_tr else 'Preferred Date'}</label><input type="date" id="bDate" /></div>
      <div><label style="font-size:12px;font-weight:700;">{'Saat' if is_tr else 'Time Slot'}</label><select id="bTime"><option>10:30</option><option>13:00</option><option>15:30</option><option>17:45</option></select></div>
    </div>
    <label style="font-size:12px;font-weight:700;">{'Uzman Tercihi' if is_tr else 'Specialist'}</label>
    <select id="bSpec"><option>{'Fark Etmez (İlk Müsait Uzman)' if is_tr else 'Any Available Lead Specialist'}</option><option>{'Uzm. Est. Defne Aksoy' if is_tr else 'Elena Vance (Lead Esthetician)'}</option><option>{'Uzm. Derin Yılmaz' if is_tr else 'Maya Lin (Holistic Sculptor)'}</option></select>
    <label style="font-size:12px;font-weight:700;">{'Adınız Soyadınız' if is_tr else 'Your Full Name'}</label>
    <input id="bName" placeholder="{'Adınız Soyadınız' if is_tr else 'Full Name'}" />
    <button class="btn" onclick="bookNow()">{d['cta']} →</button>
    <div class="toast-ok" id="bToast"></div>
  </div>
</section>
<section class="reviews-sec" id="reviews">
  <div style="text-align:center;max-width:620px;margin:0 auto;">
    <span style="font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:{ind['accent']};">{'DANIŞAN DENEYİMLERİ' if is_tr else 'CLIENT STORIES'}</span>
    <h2 style="font-family:'Cormorant Garamond',serif;font-size:38px;margin-top:8px;">{'Misafirlerimiz Ne Diyor?' if is_tr else 'Loved by Our Regulars'}</h2>
  </div>
  <div class="rev-grid">{rev_cards}</div>
</section>
<section class="faq-sec" id="faq">
  <h2 style="font-family:'Cormorant Garamond',serif;font-size:36px;text-align:center;margin-bottom:28px;">{'Sıkça Sorulan Sorular' if is_tr else 'Frequently Asked Questions'}</h2>
  {faq_html}
</section>
{demo_footer(ind, lang)}
<script>
const mItems={items_json}; let mCat='all'; let selName=mItems[0].name;
document.getElementById('bDate').valueAsDate = new Date(Date.now()+86400000);
function renderM(){{
  const list=mCat==='all'?mItems:mItems.filter(x=>x.cat===mCat);
  document.getElementById('menuList').innerHTML=list.map(x=>`<div class="menu-row ${{x.name===selName?'selected':''}}" onclick="pickM('${{x.name}}','${{x.price}}')"><div><span style="font-size:11px;text-transform:uppercase;color:{ind['accent']};font-weight:700;letter-spacing:0.8px;">${{x.cat}}</span><h4 style="font-size:17.5px;margin:3px 0;">${{x.name}}</h4><p style="font-size:13.5px;color:{ind['muted']};">${{x.desc}}</p></div><strong style="font-size:18px;color:{ind['accent']};white-space:nowrap;">${{x.price}}</strong></div>`).join('');
}}
function pickM(n,p){{selName=n;document.getElementById('selItem').value=n+' ('+p+')';renderM();}}
function filterMenu(c,b){{mCat=c;document.querySelectorAll('.m-tab').forEach(x=>x.classList.remove('active'));b.classList.add('active');renderM();}}
function bookNow(){{
  const n=document.getElementById('bName').value.trim()||('{'Misafir' if is_tr else 'Guest'}');
  const s=document.getElementById('selItem').value;
  const dt=document.getElementById('bDate').value;
  const tm=document.getElementById('bTime').value;
  const t=document.getElementById('bToast');
  t.style.display='block';
  t.innerHTML='✓ '+n+' — <strong>'+s+'</strong> ('+dt+' • '+tm+') {'randevu talebiniz başarıyla oluşturuldu!' if is_tr else 'confirmed in live demo!'}';
}}
renderM();
</script></body></html>"""


def render_bento(ind, lang):
    """Architecture B: Dark SaaS Bento Grid + Live Animated Chart + Searchable Operational Table"""
    d = ind[lang]
    is_tr = (lang == "tr")
    rows_json = str([{"c1": it[0], "c2": it[1], "c3": it[2], "c4": it[3]} for it in d["items"]]).replace("'", '"')
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
{demo_seo(ind, lang)}
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"/>
<style>
  *{{box-sizing:border-box;margin:0;padding:0;}} body{{font-family:'Inter',sans-serif;background:{ind['bg']};color:{ind['text']};line-height:1.5;}}
  .shell{{display:grid;grid-template-columns:230px 1fr;min-height:calc(100vh - 46px);}}
  aside{{background:{ind['surface']};border-right:1px solid rgba(255,255,255,0.08);padding:24px 16px;}}
  main{{padding:32px;max-width:1200px;}}
  .bento{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-bottom:24px;}}
  .b-card{{background:{ind['surface']};border:1px solid rgba(255,255,255,0.08);border-radius:16px;padding:22px;}}
  .b-big{{grid-column:span 2;}}
  .bars{{display:flex;align-items:flex-end;gap:12px;height:140px;margin-top:16px;}}
  .bar{{flex:1;background:linear-gradient(180deg,{ind['accent']},rgba(99,102,241,0.3));border-radius:6px 6px 0 0;transition:height 0.4s;}}
  table{{width:100%;border-collapse:collapse;font-size:13.5px;margin-top:14px;}}
  th{{text-align:left;color:{ind['muted']};font-size:11.5px;text-transform:uppercase;padding:10px;border-bottom:1px solid rgba(255,255,255,0.08);}}
  td{{padding:14px 10px;border-bottom:1px solid rgba(255,255,255,0.06);}}
  .pill{{padding:4px 10px;border-radius:999px;font-size:11px;font-weight:700;background:rgba(16,185,129,0.16);color:#34d399;}}
  @media(max-width:860px){{.shell,.bento{{grid-template-columns:1fr;}}.b-big{{grid-column:span 1;}}aside{{display:none;}}}}
</style></head><body>
{demo_topbar(ind, lang)}
<div class="shell">
  <aside>
    <div style="font-weight:800;font-size:17px;margin-bottom:28px;color:{ind['accent']};">{d['brand']}</div>
    <div style="font-size:13px;color:{ind['text']};padding:10px;background:rgba(255,255,255,0.06);border-radius:8px;margin-bottom:8px;">📊 {'Canlı Operasyon' if is_tr else 'Live Telemetry'}</div>
    <div style="font-size:13px;color:{ind['muted']};padding:10px;">⚡ {'Otomasyon Kuralları' if is_tr else 'Automation Rules'}</div>
    <div style="font-size:13px;color:{ind['muted']};padding:10px;">🛡️ {'Erişim & API' if is_tr else 'Security & API'}</div>
    <img src="{ind['photo']}" style="width:100%;height:120px;object-fit:cover;border-radius:12px;margin-top:24px;opacity:0.85;" alt="{d['brand']}"/>
  </aside>
  <main>
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;flex-wrap:wrap;gap:12px;">
      <div><h1 style="font-size:26px;">{d['title']}</h1><p style="color:{ind['muted']};font-size:14px;">{d['sub']}</p></div>
      <div style="display:flex;gap:6px;">
        <button onclick="setTf([40,55,70,64,88,94])" style="background:{ind['surface']};color:#fff;border:1px solid rgba(255,255,255,0.14);padding:7px 14px;border-radius:8px;cursor:pointer;">7G</button>
        <button onclick="setTf([58,72,65,82,91,98])" style="background:{ind['accent']};color:{ind['btn_text']};border:none;padding:7px 14px;border-radius:8px;font-weight:700;cursor:pointer;">30G</button>
      </div>
    </div>
    <div class="bento">
      <div class="b-card b-big">
        <div style="font-size:12px;color:{ind['muted']};font-weight:700;">{'CANLI PERFORMANS & VERİM GRAFİĞİ' if is_tr else 'REAL-TIME VELOCITY TELEMETRY'}</div>
        <div class="bars" id="bars"></div>
      </div>
      <div class="b-card" style="display:flex;flex-direction:column;justify-content:space-between;">
        <div><div style="font-size:12px;color:{ind['muted']};">{'AKTİF SİSTEM SAĞLIĞI' if is_tr else 'SYSTEM UPTIME'}</div><div style="font-size:38px;font-weight:800;color:{ind['accent']};margin:8px 0;">99.98%</div></div>
        <img src="{ind['photo']}" style="width:100%;height:110px;object-fit:cover;border-radius:10px;" alt="{d['brand']}"/>
      </div>
    </div>
    <div class="b-card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <h3>{'Canlı Kayıt & İşlem Kuyruğu' if is_tr else 'Live Operations Queue'}</h3>
        <input id="qSearch" oninput="renderT()" placeholder="{'Ara...' if is_tr else 'Filter records...'}" style="background:{ind['bg']};border:1px solid rgba(255,255,255,0.14);color:#fff;padding:8px 12px;border-radius:8px;"/>
      </div>
      <table><tbody id="tBody"></tbody></table>
    </div>
    {demo_footer(ind, lang)}
  </main>
</div>
<script>
const rows={rows_json};
function setTf(arr){{document.getElementById('bars').innerHTML=arr.map(h=>`<div class="bar" style="height:${{h}}%"></div>`).join('');}}
function renderT(){{const q=document.getElementById('qSearch').value.toLowerCase();document.getElementById('tBody').innerHTML=rows.filter(r=>r.c1.toLowerCase().includes(q)||r.c2.toLowerCase().includes(q)).map(r=>`<tr><td style="color:{ind['accent']};font-weight:700;">${{r.c1}}</td><td>${{r.c2}}</td><td><strong>${{r.c3}}</strong></td><td><span class="pill">${{r.c4}}</span></td></tr>`).join('');}}
setTf([58,72,65,82,91,98]);renderT();
</script></body></html>"""


def render_commerce(ind, lang):
    """Architecture C: Luxury Lookbook Storefront + Live Slide-Out Bag / Configurator Drawer"""
    d = ind[lang]
    is_tr = (lang == "tr")
    curr = " TL" if is_tr else ""
    pre = "" if is_tr else "$"
    items_json = str([{"id": i+1, "name": it[0], "desc": it[1], "price": it[2], "img": it[3]} for i, it in enumerate(d["items"])]).replace("'", '"')
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
{demo_seo(ind, lang)}
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet"/>
<style>
  *{{box-sizing:border-box;margin:0;padding:0;}} body{{font-family:'Inter',sans-serif;background:{ind['bg']};color:{ind['text']};}}
  .nav{{max-width:1240px;margin:0 auto;padding:20px 24px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(128,128,128,0.18);}}
  .hero-split{{max-width:1240px;margin:32px auto;padding:0 24px;display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;}}
  .hero-split img{{width:100%;height:420px;object-fit:cover;border-radius:20px;}}
  .grid{{max-width:1240px;margin:48px auto;padding:0 24px;display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:26px;}}
  .card{{background:{ind['surface']};border:1px solid rgba(128,128,128,0.18);border-radius:16px;overflow:hidden;display:flex;flex-direction:column;}}
  .card img{{width:100%;height:240px;object-fit:cover;}}
  .btn{{background:{ind['accent']};color:{ind['btn_text']};border:none;padding:12px 20px;border-radius:10px;font-weight:700;cursor:pointer;}}
  .drawer-bg{{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.5);z-index:2000;justify-content:flex-end;}}
  .drawer-bg.open{{display:flex;}}
  .drawer{{width:100%;max-width:400px;background:{ind['surface']};color:{ind['text']};height:100%;padding:24px;display:flex;flex-direction:column;}}
  @media(max-width:820px){{.hero-split{{grid-template-columns:1fr;}}}}
</style></head><body>
{demo_topbar(ind, lang)}
<div class="nav"><strong style="font-family:'Cormorant Garamond',serif;font-size:26px;letter-spacing:1.5px;">{d['brand']}</strong>
<button class="btn" onclick="openD(true)">{'Sepet / Liste' if is_tr else 'Bag'} (<span id="cnt">0</span>)</button></div>
<section class="hero-split">
  <div><span style="font-size:12px;font-weight:700;color:{ind['accent']};text-transform:uppercase;">{d['tag']}</span>
  <h1 style="font-family:'Cormorant Garamond',serif;font-size:52px;line-height:1.08;margin:14px 0;">{d['title']}</h1>
  <p style="color:{ind['muted']};margin-bottom:24px;">{d['sub']}</p>
  <a href="#grid" class="btn" style="text-decoration:none;display:inline-block;">{d['cta']} ↓</a></div>
  <img src="{ind['photo']}" alt="{d['brand']}"/>
</section>
<section class="grid" id="grid"></section>
<div class="drawer-bg" id="drawer" onclick="if(event.target===this)openD(false)">
  <div class="drawer">
    <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid rgba(128,128,128,0.2);">
      <h3>{'Seçilenler' if is_tr else 'Your Bag'}</h3><button onclick="openD(false)" style="border:none;background:none;color:inherit;font-size:20px;cursor:pointer;">✕</button>
    </div>
    <div id="cList" style="flex:1;overflow-y:auto;padding:12px 0;"></div>
    <div style="border-top:1px solid rgba(128,128,128,0.2);padding-top:16px;">
      <div style="display:flex;justify-content:space-between;font-weight:700;font-size:18px;margin-bottom:12px;"><span>{'Toplam' if is_tr else 'Subtotal'}</span><span id="tot">{pre}0{curr}</span></div>
      <button class="btn" style="width:100%;" onclick="document.getElementById('cOk').style.display='block'">{'Güvenli Devam Et →' if is_tr else 'Proceed to Checkout →'}</button>
      <div id="cOk" style="display:none;margin-top:12px;padding:10px;border-radius:8px;background:rgba(16,185,129,0.14);color:#10b981;font-size:13px;font-weight:600;">✓ {'Sipariş / Randevu özeti demo olarak onaylandı!' if is_tr else 'Checkout summary verified in live demo!'}</div>
    </div>
  </div>
</div>
{demo_footer(ind, lang)}
<script>
const prods={items_json}; let cart=[];
document.getElementById('grid').innerHTML=prods.map(p=>`<div class="card"><img src="${{p.img}}" alt="${{p.name}}"/><div style="padding:20px;flex:1;display:flex;flex-direction:column;"><h3>${{p.name}}</h3><p style="font-size:13px;color:{ind['muted']};margin:6px 0 14px;">${{p.desc}}</p><strong style="font-size:18px;color:{ind['accent']};margin-bottom:14px;">{pre}${{p.price.toLocaleString()}}{curr}</strong><button class="btn" style="margin-top:auto;" onclick="addC(${{p.id}})">{'Sepete Ekle' if is_tr else 'Add to Bag'}</button></div></div>`).join('');
function addC(id){{const p=prods.find(x=>x.id===id);const e=cart.find(x=>x.id===id);if(e)e.q++;else cart.push({{...p,q:1}});upd();openD(true);}}
function upd(){{document.getElementById('cnt').textContent=cart.reduce((s,i)=>s+i.q,0);document.getElementById('tot').textContent='{pre}'+cart.reduce((s,i)=>s+i.q*i.price,0).toLocaleString()+'{curr}';document.getElementById('cList').innerHTML=cart.map(i=>`<div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid rgba(128,128,128,0.15);"><span>${{i.q}}x ${{i.name}}</span><strong>{pre}${{(i.q*i.price).toLocaleString()}}{curr}</strong></div>`).join('');}}
function openD(o){{document.getElementById('drawer').classList.toggle('open',o);}}
</script></body></html>"""


def render_architectural(ind, lang):
    """Architecture D: Swiss Executive Grid + Filterable Case Showcase + Sticky Inquiry Panel"""
    d = ind[lang]
    is_tr = (lang == "tr")
    cards = "".join([f"""
      <div style="background:{ind['surface']};border:1px solid rgba(128,128,128,0.18);border-radius:18px;overflow:hidden;">
        <img src="{it[3]}" style="width:100%;height:220px;object-fit:cover;" alt="{it[0]}"/>
        <div style="padding:22px;">
          <span style="font-size:11.5px;font-weight:700;color:{ind['accent']};text-transform:uppercase;">{it[2]}</span>
          <h3 style="font-size:19px;margin:6px 0 8px;">{it[0]}</h3>
          <p style="font-size:13.5px;color:{ind['muted']};">{it[1]}</p>
        </div>
      </div>""" for it in d["items"]])
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
{demo_seo(ind, lang)}
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet"/>
<style>
  *{{box-sizing:border-box;margin:0;padding:0;}} body{{font-family:'Inter',sans-serif;background:{ind['bg']};color:{ind['text']};line-height:1.6;}}
  .wrap{{max-width:1220px;margin:0 auto;padding:0 24px;}}
  .hero{{padding:56px 0;display:grid;grid-template-columns:1.15fr 0.85fr;gap:48px;align-items:center;border-bottom:1px solid rgba(128,128,128,0.16);}}
  h1{{font-family:'Playfair Display',serif;font-size:clamp(36px,4.8vw,56px);line-height:1.08;margin:14px 0 18px;}}
  .grid-3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:26px;padding:64px 0;}}
  .cta-band{{background:{ind['surface']};border:1px solid rgba(128,128,128,0.2);border-radius:22px;padding:42px;margin-bottom:72px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:20px;}}
  .btn{{background:{ind['accent']};color:{ind['btn_text']};padding:14px 28px;border-radius:10px;text-decoration:none;font-weight:700;display:inline-block;}}
  @media(max-width:860px){{.hero{{grid-template-columns:1fr;}}}}
</style></head><body>
{demo_topbar(ind, lang)}
<div class="wrap">
  <section class="hero">
    <div><span style="font-size:12px;font-weight:700;letter-spacing:1.2px;color:{ind['accent']};text-transform:uppercase;">{d['brand']} • {d['tag']}</span>
    <h1>{d['title']}</h1>
    <p style="color:{ind['muted']};font-size:17px;margin-bottom:28px;">{d['sub']}</p>
    <a href="#consult" class="btn">{d['cta']} →</a></div>
    <img src="{ind['photo']}" style="width:100%;height:420px;object-fit:cover;border-radius:20px;box-shadow:0 24px 50px rgba(0,0,0,0.14);" alt="{d['brand']}"/>
  </section>
  <section class="grid-3">{cards}</section>
  <section class="cta-band" id="consult">
    <div><h2 style="font-family:'Playfair Display',serif;font-size:30px;margin-bottom:6px;">{'Projeniz İçin Hızlı Değerlendirme' if is_tr else 'Request Executive Consultation'}</h2>
    <p style="color:{ind['muted']};font-size:14px;">{'2 saat içinde uzman ekibimizden dönüş alın.' if is_tr else 'Direct partner review within 2 business hours.'}</p></div>
    <a href="https://wa.me/905377029954" target="_blank" class="btn">{d['cta']} →</a>
  </section>
</div>
{demo_footer(ind, lang)}
</body></html>"""


def render_demo(ind, lang):
    arch = ind["arch"]
    if arch == "editorial":
        return render_editorial(ind, lang)
    elif arch == "bento":
        return render_bento(ind, lang)
    elif arch == "commerce":
        return render_commerce(ind, lang)
    return render_architectural(ind, lang)


def render_hub(lang):
    is_tr = (lang == "tr")
    title = "GKM AI Otomasyon & Web Stüdyosu | 12 Sektöre Özel Canlı Sistem" if is_tr else "Wildlight AI Automation & Web Studio | 12 Live Industry Systems"
    h1 = "İşletmeler İçin <span>AI Otomasyon</span>, E-Ticaret &amp; Yüksek Dönüşümlü Web Sistemleri." if is_tr else "AI Workflow Automation, <span>E-Commerce</span> &amp; High-Converting Web Systems."
    sub = "Her sektöre özel farklı mimari, gerçek fotoğraf ve etkileşimli modüllerle hazırlanmış 12 canlı sistemi test edin." if is_tr else "12 bespoke industry systems built across 4 distinct UI architectures—test interactive menus, live carts, and SaaS telemetry."
    cards = "".join([f"""
        <div class="demo-card" data-cat="{ind['cat']}">
          <div class="thumb-wrap"><img src="{ind['photo']}" alt="{ind[lang]['brand']}" loading="lazy" />
          <span class="thumb-tag" style="background:{ind['accent']}; color:{ind['btn_text']};">{ind[lang]['tag']}</span></div>
          <div class="card-content">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
              <h3>{ind[lang]['brand']}</h3><span class="price-pill">{ind[lang]['price']}</span>
            </div>
            <p>{ind[lang]['sub']}</p>
            <a href="demos/{ind['slug']}" class="launch-btn">{'Canlı Demoyu Aç →' if is_tr else 'Launch Live Demo →'}</a>
          </div>
        </div>""" for ind in INDUSTRIES])
    hub_url = "https://muhendislik.gkmelektrik.com/web-tasarim/" if is_tr else "https://gokmen-54.github.io/wildlight-backdrops/web-studio/"
    hub_kw = "sakarya web tasarım, adapazarı web sitesi, işletme yazılımları, e-ticaret sitesi, ai otomasyon, admin paneli" if is_tr else "ai workflow automation, custom website templates, luxury ecommerce design, saas dashboard ui, wildlight web studio"
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
{seo_meta_tags(title, sub, hub_kw, hub_url, PHOTOS["corp"])}
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Playfair+Display:wght@700&display=swap" rel="stylesheet"/>
<style>
  :root{{--bg:#050811;--surface:#0c1222;--border:rgba(255,255,255,0.09);--text:#f8fafc;--muted:#94a3b8;--accent:#38bdf8;}}
  *{{box-sizing:border-box;margin:0;padding:0;}} body{{font-family:'Inter',sans-serif;background:var(--bg);color:var(--text);line-height:1.6;}}
  .container{{max-width:1260px;margin:0 auto;padding:0 24px;}} header{{padding:22px 0;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid var(--border);flex-wrap:wrap;gap:12px;}}
  .logo{{font-weight:800;font-size:19px;color:#fff;text-decoration:none;display:flex;align-items:center;gap:10px;}} .logo-badge{{background:linear-gradient(135deg,#38bdf8,#6366f1);padding:4px 10px;border-radius:8px;font-size:13px;}}
  .hero{{text-align:center;padding:64px 0 38px;max-width:860px;margin:0 auto;}} h1{{font-family:'Playfair Display',serif;font-size:clamp(34px,5vw,56px);line-height:1.1;margin-bottom:16px;}}
  h1 span{{background:linear-gradient(135deg,#38bdf8,#a5b4fc,#fbbf24);-webkit-background-clip:text;-webkit-text-fill-color:transparent;}}
  .filters{{display:flex;justify-content:center;gap:10px;margin-bottom:36px;flex-wrap:wrap;}} .f-btn{{background:var(--surface);color:var(--muted);border:1px solid var(--border);padding:9px 20px;border-radius:999px;font-weight:600;font-size:13px;cursor:pointer;}}
  .f-btn.active{{background:var(--accent);color:#050811;border-color:var(--accent);}} .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:26px;padding-bottom:80px;}}
  .demo-card{{background:var(--surface);border:1px solid var(--border);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;transition:transform 0.25s;}} .demo-card:hover{{transform:translateY(-5px);border-color:rgba(56,189,248,0.5);}}
  .thumb-wrap{{height:210px;position:relative;overflow:hidden;}} .thumb-wrap img{{width:100%;height:100%;object-fit:cover;}}
  .thumb-tag{{position:absolute;bottom:12px;left:12px;font-size:11px;font-weight:700;padding:5px 10px;border-radius:6px;text-transform:uppercase;}}
  .card-content{{padding:22px;flex:1;display:flex;flex-direction:column;}} .price-pill{{font-size:12px;font-weight:700;color:#34d399;background:rgba(16,185,129,0.12);padding:3px 9px;border-radius:6px;}}
  .card-content p{{color:var(--muted);font-size:13.5px;margin:8px 0 20px;flex:1;}} .launch-btn{{display:block;text-align:center;background:linear-gradient(135deg,#38bdf8,#6366f1);color:#fff;text-decoration:none;padding:12px;border-radius:10px;font-weight:700;font-size:14px;}}
</style></head><body><div class="container">
<header><a href="index.html" class="logo"><span class="logo-badge">W</span> {'GKM Web & AI Stüdyosu' if is_tr else 'Wildlight Web Studio'}</a>
<div style="display:flex;gap:10px;flex-wrap:wrap;">
  <a href="https://gokmen07.gumroad.com/l/krvuxu" target="_blank" style="background:rgba(56,189,248,0.14);border:1px solid rgba(56,189,248,0.4);color:#38bdf8;padding:9px 15px;border-radius:10px;text-decoration:none;font-weight:700;font-size:13px;">{'Ücretsiz Şablon ($0+)' if is_tr else 'Free Template ($0+)'}</a>
  <a href="https://gokmen07.gumroad.com/l/feugbt" target="_blank" style="background:linear-gradient(135deg,#f59e0b,#d97706);color:#050811;padding:9px 16px;border-radius:10px;text-decoration:none;font-weight:800;font-size:13px;">{'12 Şablon Al ($49)' if is_tr else 'Buy All 12 ($49)'}</a>
</div></header>
<section class="hero"><h1>{h1}</h1><p style="color:var(--muted);margin-bottom:28px;">{sub}</p>
<div class="filters">
  <button class="f-btn active" onclick="filterDemos('all',this)">{'Tümü (12)' if is_tr else 'All (12)'}</button>
  <button class="f-btn" onclick="filterDemos('business',this)">{'Kurumsal & B2B' if is_tr else 'Corporate & B2B'}</button>
  <button class="f-btn" onclick="filterDemos('ecommerce',this)">{'E-Ticaret & SaaS' if is_tr else 'E-Commerce & SaaS'}</button>
  <button class="f-btn" onclick="filterDemos('lifestyle',this)">{'Sağlık, Turizm & Yaşam' if is_tr else 'Medical & Lifestyle'}</button>
</div></section>
<div class="grid">{cards}</div></div>
<script>function filterDemos(c,b){{document.querySelectorAll('.f-btn').forEach(x=>x.classList.remove('active'));b.classList.add('active');document.querySelectorAll('.demo-card').forEach(x=>x.style.display=(c==='all'||x.dataset.cat===c)?'flex':'none');}}</script></body></html>"""


def render_outreach(lang):
    is_tr = (lang == "tr")
    base_url = "https://muhendislik.gkmelektrik.com/web-tasarim/demos/" if is_tr else "https://gokmen-54.github.io/wildlight-backdrops/web-studio/demos/"
    options = "".join([f'<option value="{ind["slug"]}" data-tag="{ind[lang]["tag"]}">{ind[lang]["tag"]} — {ind[lang]["brand"]}</option>' for ind in INDUSTRIES])
    default_biz = '"İşletmeniz"' if is_tr else '"your team"'
    msg_expr = (
        '`Merhaba ${biz} ekibi,\\n\\nSizin sektörünüze (${tag}) özel çalışan canlı bir önizleme hazırladım:\\n\\n👉 Canlı Demo: ${link}`'
        if is_tr else
        '`Hi ${biz} team,\\n\\nI put together a live interactive prototype tailored for ${tag}:\\n\\n👉 Live Demo: ${link}`'
    )
    out_url = "https://muhendislik.gkmelektrik.com/web-tasarim/outreach.html" if is_tr else "https://gokmen-54.github.io/wildlight-backdrops/web-studio/outreach.html"
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
{seo_meta_tags('Müşteri Teklif Üretici | GKM Web Tasarım' if is_tr else 'Client Outreach Generator | Wildlight Web Studio', '2 adımlı müşteri teklif ve canlı demo gönderici.', 'web tasarım teklif, müşteri bulma, gkm, wildlight', out_url, PHOTOS['corp'])}</head>
<body style="font-family:Inter,sans-serif;background:#050811;color:#fff;padding:32px;"><div style="max-width:700px;margin:0 auto;background:#0c1222;padding:28px;border-radius:16px;">
<a href="index.html" style="color:#38bdf8;text-decoration:none;">← {'Geri' if is_tr else 'Back'}</a><h2>{'Müşteri Mesaj Üretici' if is_tr else 'Outreach Generator'}</h2>
<input id="biz" placeholder="{'İşletme Adı' if is_tr else 'Company'}" oninput="gen()" style="width:100%;padding:10px;margin:12px 0;background:#050811;color:#fff;border:1px solid #334155;border-radius:8px;"/>
<select id="ind" onchange="gen()" style="width:100%;padding:10px;margin-bottom:12px;background:#050811;color:#fff;border:1px solid #334155;border-radius:8px;">{options}</select>
<textarea id="out" rows="6" style="width:100%;padding:10px;background:#050811;color:#fff;border:1px solid #334155;border-radius:8px;"></textarea>
</div><script>function gen(){{const biz=document.getElementById('biz').value||{default_biz};const s=document.getElementById('ind');const link="{base_url}"+s.value;const tag=s.options[s.selectedIndex].dataset.tag;document.getElementById('out').value={msg_expr};}}gen();</script></body></html>"""


def build_edition(target_dir, lang):
    demos_dir = os.path.join(target_dir, "demos")
    os.makedirs(demos_dir, exist_ok=True)
    with open(os.path.join(target_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_hub(lang))
    with open(os.path.join(target_dir, "outreach.html"), "w", encoding="utf-8") as f:
        f.write(render_outreach(lang))
    for ind in INDUSTRIES:
        with open(os.path.join(demos_dir, ind["slug"]), "w", encoding="utf-8") as f:
            f.write(render_demo(ind, lang))
    print(f"[+] Built 12 bespoke {lang.upper()} demos across 4 architectures in {target_dir}")


if __name__ == "__main__":
    build_edition(BASE_DIR, "en")
    build_edition(GKM_DIR, "tr")

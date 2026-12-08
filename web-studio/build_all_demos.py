#!/usr/bin/env python3
"""
Builds 12 Ultra-Premium Industry Web Demos + Main Agency Showcase
for BOTH:
  1. International English Edition -> wildlight_showcase/web-studio/
  2. Turkish Edition -> gkm_engineering_hub/docs/web-tasarim/
Zero emoji placeholders: uses verified 200 OK high-res photography,
bespoke sector palettes, and real interactive tools per industry.
"""

import os
import json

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
        "slug": "corporate-business.html",
        "cat": "business",
        "photo": PHOTOS["corp"],
        "bg": "#070b14", "surface": "#0f172a", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#d4af37", "btn_text": "#070b14",
        "font_head": "Playfair Display",
        "en": {
            "brand": "AETHERIS GLOBAL", "tag": "Corporate & B2B Consulting",
            "title": "Precision Strategy for Global Market Leaders.",
            "sub": "We architect resilient supply chains, digital transformation roadmaps, and cross-border expansion frameworks.",
            "cta": "Book Strategy Call", "price": "$490",
            "stats": [("$2.4B+", "Client Revenue Unlocked"), ("38%", "Avg. Cost Reduction"), ("99.2%", "Retention Rate")],
            "cards": [
                ("Digital Transformation", "Modernize legacy ERP workflows and deploy automated executive BI pipelines.", PHOTOS["saas"]),
                ("Global Supply Chain", "Eliminate bottlenecks across 18 international trade corridors with predictive analytics.", PHOTOS["factory"]),
                ("M&A Advisory", "Commercial due diligence and post-merger integration for mid-market leaders.", PHOTOS["corp"]),
            ],
            "calc_title": "Operational Savings Estimator", "calc_label": "Annual Company Revenue ($M)", "calc_unit": "M", "calc_mult": 82000, "calc_suffix": " Projected Annual Savings"
        },
        "tr": {
            "brand": "AETHERIS DANIŞMANLIK", "tag": "Kurumsal & B2B Danışmanlık",
            "title": "Küresel Pazar Liderleri İçin Stratejik Mühendislik.",
            "sub": "İşletmeniz için yüksek dönüşümlü kurumsal kimlik, dijital dönüşüm ve B2B müşteri kazanım altyapıları kuruyoruz.",
            "cta": "Strateji Görüşmesi Planla", "price": "14.900 TL",
            "stats": [("140+", "Kurumsal Referans"), ("%38", "Operasyonel Tasarruf"), ("%99.2", "Müşteri Memnuniyeti")],
            "cards": [
                ("Dijital Dönüşüm", "Eski iş süreçlerini modernize edin, bulut tabanlı yönetim panellerine geçin.", PHOTOS["saas"]),
                ("Tedarik & Operasyon", "Üretim ve lojistik hatlarınızda anlık veri takibi ile maliyetleri düşürün.", PHOTOS["factory"]),
                ("Kurumsal Büyüme", "Uluslararası pazarlara açılmak için güven veren çok dilli web mimarisi.", PHOTOS["corp"]),
            ],
            "calc_title": "Yıllık Verimlilik Kazancı Hesaplayıcı", "calc_label": "Yıllık Şirket Cirosu (Milyon TL)", "calc_unit": "M TL", "calc_mult": 82000, "calc_suffix": " TL Tahmini Yıllık Kazanç"
        }
    },
    {
        "slug": "ecommerce-store.html",
        "cat": "ecommerce",
        "photo": PHOTOS["watch"],
        "bg": "#faf8f5", "surface": "#ffffff", "text": "#181615", "muted": "#6b6560", "accent": "#b86b43", "btn_text": "#ffffff",
        "font_head": "Cormorant Garamond",
        "en": {
            "brand": "VÉLOURA ATELIER", "tag": "Luxury E-Commerce Storefront",
            "title": "Crafted Objects for Modern Living.",
            "sub": "Editorial luxury retail experience engineered for maximum conversion, variant selection, and instant mobile checkout.",
            "cta": "Shop Collection", "price": "$1,290",
            "stats": [("4.9★", "Verified Buyer Rating"), ("24h", "Express DHL Dispatch"), ("100%", "Stripe & Apple Pay Ready")],
            "cards": [
                ("Chronograph No. 04 — $340", "Sapphire crystal, surgical-grade steel, and Italian calfskin strap.", PHOTOS["watch"]),
                ("Milano Weekender Tote — $290", "Full-grain vegetable-tanned leather crafted in Florence.", PHOTOS["leather"]),
                ("Studio Reference ANC — $420", "Acoustic aluminum chambers with 45-hour lossless battery.", PHOTOS["audio"]),
            ],
            "calc_title": "Interactive Cart & Revenue Simulator", "calc_label": "Monthly Store Visitors (x1,000)", "calc_unit": "K Visits", "calc_mult": 480, "calc_suffix": " Estimated Monthly Sales ($)"
        },
        "tr": {
            "brand": "VÉLOURA ATELIER", "tag": "Lüks E-Ticaret Mağazası",
            "title": "Modern Yaşam İçin Zamansız Tasarımlar.",
            "sub": "Yüksek sepet ortalaması, hızlı mobil ödeme (iyzico/PayTR/Stripe) ve canlı stok yönetimi için tasarlanmış mağaza vitrini.",
            "cta": "Koleksiyonu İncele", "price": "24.900 TL",
            "stats": [("4.9★", "Müşteri Puanı"), ("24 Saat", "Aynı Gün Kargo"), ("%100", "iyzico & PayTR Uyumlu")],
            "cards": [
                ("Kronograf Seri 04 — 8.900 TL", "Safir cam, 316L paslanmaz çelik kasa ve el işçiliği deri kayış.", PHOTOS["watch"]),
                ("Milano Deri Çanta — 7.400 TL", "Birinci sınıf hakiki dana derisi ve özel pirinç aksesuarlar.", PHOTOS["leather"]),
                ("Studio Referans Kulaklık — 11.200 TL", "Aktif gürültü engelleme ve 45 saat kesintisiz stüdyo kalitesi.", PHOTOS["audio"]),
            ],
            "calc_title": "Mağaza Ciro Potansiyeli Hesaplayıcı", "calc_label": "Aylık Ziyaretçi Sayısı (Bin)", "calc_unit": "BİN", "calc_mult": 14500, "calc_suffix": " TL Tahmini Aylık Ciro"
        }
    },
    {
        "slug": "admin-dashboard.html",
        "cat": "ecommerce",
        "photo": PHOTOS["saas"],
        "bg": "#090d16", "surface": "#131c2e", "text": "#f1f5f9", "muted": "#94a3b8", "accent": "#6366f1", "btn_text": "#ffffff",
        "font_head": "Inter",
        "en": {
            "brand": "NEXUSOPS ERP", "tag": "SaaS & Enterprise Admin Panel",
            "title": "Real-Time Command Center for Growing Teams.",
            "sub": "Unify orders, CRM pipelines, live revenue telemetry, and automated role permissions in one ultra-fast dashboard.",
            "cta": "Request Custom Panel", "price": "$2,490",
            "stats": [("$148K", "Monthly Net Volume"), ("99.98%", "API Uptime SLA"), ("1,482", "Active Workspaces")],
            "cards": [
                ("Live Revenue Telemetry", "Interactive timeframe analytics with automated anomaly & churn alerts.", PHOTOS["saas"]),
                ("Multi-Warehouse Inventory", "Real-time SKU tracking, barcode sync, and automated supplier reorder.", PHOTOS["factory"]),
                ("Role-Based Access & API", "Enterprise SSO, audit logs, and REST/Webhook automation endpoints.", PHOTOS["corp"]),
            ],
            "calc_title": "Team Automation ROI Calculator", "calc_label": "Manual Hours Saved / Week", "calc_unit": " hrs/wk", "calc_mult": 2600, "calc_suffix": " Annual Payroll Saved ($)"
        },
        "tr": {
            "brand": "NEXUSOPS ERP", "tag": "SaaS & Kurumsal Yönetim Paneli",
            "title": "İşletmeniz İçin Tek Merkezden Tam Kontrol.",
            "sub": "Sipariş takibi, cari hesap, stok yönetimi, canlı ciro grafikleri ve personel yetkilendirmeyi tek panelde birleştirin.",
            "cta": "Özel Panel Talep Et", "price": "39.000 TL",
            "stats": [("7/24", "Anlık Veri Senkronu"), ("%99.98", "Kesintisiz Çalışma"), ("10x", "Daha Hızlı Raporlama")],
            "cards": [
                ("Canlı Ciro & Karlılık Analizi", "Günlük, haftalık ve aylık net karlılık ile tahsilat takibi.", PHOTOS["saas"]),
                ("Depo & Stok Otomasyonu", "Barkod entegrasyonu, kritik stok uyarıları ve otomatik sipariş.", PHOTOS["factory"]),
                ("Yetkilendirme & API Altyapısı", "Muhasebe, e-ticaret ve kargo firmalarıyla tam entegre çalışma.", PHOTOS["corp"]),
            ],
            "calc_title": "Otomasyon Zaman Tasarrufu Hesaplayıcı", "calc_label": "Haftalık Kazanılan Manuel İş Saati", "calc_unit": " Saat/Hafta", "calc_mult": 48000, "calc_suffix": " TL Yıllık İşgücü Tasarrufu"
        }
    },
    {
        "slug": "medical-clinic.html",
        "cat": "lifestyle",
        "photo": PHOTOS["medical"],
        "bg": "#f8fafc", "surface": "#ffffff", "text": "#0f172a", "muted": "#475569", "accent": "#0d9488", "btn_text": "#ffffff",
        "font_head": "Playfair Display",
        "en": {
            "brand": "AURADENT & CLINIC", "tag": "Medical & Dental Aesthetics",
            "title": "Precision Care Meets Modern Comfort.",
            "sub": "Designed for dental clinics, aesthetic surgeons, and private medical practices to convert international health-tourism patients.",
            "cta": "Book Consultation", "price": "$590",
            "stats": [("12,000+", "Smiles Restored"), ("4.95★", "Google Verified"), ("15 Min", "3D Digital Scan")],
            "cards": [
                ("Digital Smile Design", "3D intraoral scanning and natural porcelain veneers tailored to facial harmony.", PHOTOS["medical"]),
                ("Implantology Center", "Swiss-grade titanium implants with painless guided surgical protocols.", PHOTOS["medical2"]),
                ("VIP Health Tourism", "Airport transfer, 5-star hotel coordination, and multilingual patient desk.", PHOTOS["hotel"]),
            ],
            "calc_title": "Instant Treatment Estimate", "calc_label": "Number of Veneers / Implants", "calc_unit": " Units", "calc_mult": 320, "calc_suffix": " Estimated Package ($)"
        },
        "tr": {
            "brand": "AURADENT KLİNİK", "tag": "Diş & Estetik Sağlık Kliniği",
            "title": "Sağlığınız ve Gülüşünüz İçin Modern Dokunuş.",
            "sub": "Diş poliklinikleri, estetik merkezleri ve özel doktor muayenehaneleri için online randevulu, güven veren web tasarımı.",
            "cta": "Online Randevu Al", "price": "14.900 TL",
            "stats": [("12.000+", "Mutlu Hasta"), ("4.95★", "Google Yorumu"), ("3D", "Dijital Tarama")],
            "cards": [
                ("Dijital Gülüş Tasarımı", "3 boyutlu ağız içi tarama ile yüz hatlarınıza özel zirkonyum ve lamina.", PHOTOS["medical"]),
                ("İmplant & Cerrahi", "Ağrısız dijital kılavuzlu implant ve uzman hekim kadrosu.", PHOTOS["medical2"]),
                ("Sağlık Turizmi Altyapısı", "Çok dilli (EN/DE/AR) hasta karşılama ve WhatsApp ön muayene hattı.", PHOTOS["hotel"]),
            ],
            "calc_title": "Tahmini Tedavi Planlayıcı", "calc_label": "Planlanan İşlem / Diş Sayısı", "calc_unit": " Adet", "calc_mult": 6500, "calc_suffix": " TL Tahmini Başlangıç"
        }
    },
    {
        "slug": "real-estate.html",
        "cat": "business",
        "photo": PHOTOS["estate"],
        "bg": "#111315", "surface": "#1a1d21", "text": "#f5f2eb", "muted": "#a19c94", "accent": "#c8a97e", "btn_text": "#111315",
        "font_head": "Cormorant Garamond",
        "en": {
            "brand": "VANGUARD ESTATES", "tag": "Luxury Real Estate & Architecture",
            "title": "Architectural Residences & Private Villas.",
            "sub": "Showcase high-ticket developments, interactive floor plans, and investment yields for discerning global buyers.",
            "cta": "Schedule Private Viewing", "price": "$690",
            "stats": [("$420M", "Portfolio Listed"), ("8.4%", "Avg. Rental Yield"), ("28", "Exclusive Penthouses")],
            "cards": [
                ("The Horizon Villa — $2.8M", "5 Bed • Infinity Saltwater Pool • Smart Home Automation.", PHOTOS["estate"]),
                ("Skyline Penthouse — $1.9M", "Panoramic city views, private elevator, and concierge terrace.", PHOTOS["estate2"]),
                ("Nordic Loft Residence — $940K", "Minimalist oak interiors with floor-to-ceiling thermal glass.", PHOTOS["estate3"]),
            ],
            "calc_title": "Investment & Mortgage Estimator", "calc_label": "Property Value ($100K steps)", "calc_unit": "00K $", "calc_mult": 520, "calc_suffix": " Est. Monthly Payment ($)"
        },
        "tr": {
            "brand": "VANGUARD GAYRİMENKUL", "tag": "Lüks Emlak & İnşaat Projeleri",
            "title": "Seçkin Yaşam Alanları ve Yüksek Yatırım Değeri.",
            "sub": "İnşaat firmaları, konut projeleri ve lüks gayrimenkul ofisleri için portföy filtrelemeli kurumsal vitrin.",
            "cta": "Özel Sunum Talep Et", "price": "16.500 TL",
            "stats": [("420M+ TL", "Aktif Portföy"), ("%8.4", "Yıllık Kira Getirisi"), ("28", "Özel Villa & Rezidans")],
            "cards": [
                ("Horizon Deniz Manzaralı Villa", "5+1 • Müstakil Sonsuzluk Havuzu • Akıllı Ev Otomasyonu.", PHOTOS["estate"]),
                ("Skyline Rezidans Katı", "Panoramik şehir manzarası, özel asansör ve 7/24 güvenlik.", PHOTOS["estate2"]),
                ("Minimalist Bahçe Dubleks", "Doğal ahşap mimari, yerden ısıtma ve yüksek tavanlı salon.", PHOTOS["estate3"]),
            ],
            "calc_title": "Kredi & Yatırım Geri Dönüş Hesaplayıcı", "calc_label": "Yatırım Tutarı (Milyon TL)", "calc_unit": " Milyon TL", "calc_mult": 7500, "calc_suffix": " TL Tahmini Aylık Kira Getirisi"
        }
    },
    {
        "slug": "restaurant-bistro.html",
        "cat": "lifestyle",
        "photo": PHOTOS["food"],
        "bg": "#180d10", "surface": "#251418", "text": "#fbf7f0", "muted": "#cbbcb6", "accent": "#e0a96d", "btn_text": "#180d10",
        "font_head": "Playfair Display",
        "en": {
            "brand": "L'OSTERIA AURELIA", "tag": "Fine Dining & Boutique Cafe",
            "title": "Fire, Heritage & Seasonal Gastronomy.",
            "sub": "Captivate guests with mouth-watering dish photography, instant QR digital menus, and frictionless table reservations.",
            "cta": "Reserve a Table", "price": "$490",
            "stats": [("4.9★", "Michelin Guide Listed"), ("18:00", "Wood-Fire Service"), ("65", "Intimate Seats")],
            "cards": [
                ("Dry-Aged Ribeye — $54", "45-day aged prime cut finished over olive wood embers & truffle jus.", PHOTOS["food2"]),
                ("Chef's Tasting Menu — $110", "Seven seasonal courses paired with rare Mediterranean vintages.", PHOTOS["food"]),
                ("Artisanal Espresso Bar", "Single-origin roasts and warm sourdough pastries every morning.", PHOTOS["food3"]),
            ],
            "calc_title": "Private Dining & Event Estimator", "calc_label": "Number of Guests", "calc_unit": " Guests", "calc_mult": 95, "calc_suffix": " Estimated Event Menu ($)"
        },
        "tr": {
            "brand": "AURELIA RESTORAN", "tag": "Restoran, Kafe & QR Menü",
            "title": "Odun Ateşinde Lezzet ve Modern Gastronomi.",
            "sub": "Restoran, kafe ve pastaneler için iştah açıcı görseller, mobil QR menü ve anında WhatsApp masa rezervasyonu.",
            "cta": "Masa Rezervasyonu Yap", "price": "12.900 TL",
            "stats": [("4.9★", "Misafir Puanı"), ("QR Menü", "Anlık Fiyat Güncelleme"), ("VIP", "Özel Davet Alanı")],
            "cards": [
                ("45 Gün Dinlendirilmiş Antrikot", "Meşe odunu közünde mühürlenmiş özel soslu imza tabak.", PHOTOS["food2"]),
                ("Şefin Tadım Menüsü", "Mevsimlik taze ürünlerle hazırlanan 5 aşamalı akşam deneyimi.", PHOTOS["food"]),
                ("Artizan Kahve & Kahvaltı", "Üçüncü nesil nitelikli kahve çekirdekleri ve günlük kruvasanlar.", PHOTOS["food3"]),
            ],
            "calc_title": "Grup & Özel Davet Bütçe Hesaplayıcı", "calc_label": "Misafir Sayısı", "calc_unit": " Kişi", "calc_mult": 1150, "calc_suffix": " TL Tahmini Davet Tutarı"
        }
    },
    {
        "slug": "law-firm.html",
        "cat": "business",
        "photo": PHOTOS["law"],
        "bg": "#0c1118", "surface": "#151d29", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#c9a24d", "btn_text": "#0c1118",
        "font_head": "Playfair Display",
        "en": {
            "brand": "STERLING & VANCE LLP", "tag": "Law Firm & Legal Advisory",
            "title": "Decisive Counsel for Complex Litigation.",
            "sub": "Authoritative digital presence for law firms, corporate attorneys, and tax advisors to earn immediate client trust.",
            "cta": "Request Case Review", "price": "$540",
            "stats": [("94%", "Favorable Outcomes"), ("25+ Yrs", "Trial Experience"), ("$680M", "Claims Protected")],
            "cards": [
                ("Corporate & Commercial Law", "Cross-border contracts, shareholder disputes, and IP protection.", PHOTOS["law"]),
                ("Real Estate & Arbitration", "Commercial lease structuring, zoning, and international arbitration.", PHOTOS["corp"]),
                ("Private Wealth & Tax", "Asset protection structures and executive compliance advisory.", PHOTOS["estate2"]),
            ],
            "calc_title": "Retainer & Advisory Scope Estimator", "calc_label": "Monthly Advisory Hours Needed", "calc_unit": " hrs/mo", "calc_mult": 280, "calc_suffix": " Est. Monthly Retainer ($)"
        },
        "tr": {
            "brand": "KAYA & DEMİR HUKUK", "tag": "Hukuk Bürosu & Avukatlık",
            "title": "Karmaşık Davalarda Kararlı ve Güvenilir Temsil.",
            "sub": "Avukatlık büroları ve hukuk danışmanları için prestijli, KVKK uyumlu ve doğrudan müvekkil randevusu alan web tasarımı.",
            "cta": "Ön Görüşme Talep Et", "price": "13.900 TL",
            "stats": [("%94", "Başarılı Çözüm"), ("20+ Yıl", "Dava Tecrübesi"), ("7/24", "Kurumsal Müvekkil Desteği")],
            "cards": [
                ("Ticaret ve Şirketler Hukuku", "Sözleşme hazırlığı, şirket birleşmeleri ve ticari alacak takibi.", PHOTOS["law"]),
                ("Gayrimenkul & İnşaat Hukuku", "Kat karşılığı inşaat sözleşmeleri, tapu ve kira davaları.", PHOTOS["corp"]),
                ("İş ve Sosyal Güvenlik Hukuku", "Şirket içi KVKK uyumu, iş sözleşmeleri ve arabuluculuk.", PHOTOS["estate2"]),
            ],
            "calc_title": "Kurumsal Danışmanlık Kapsam Hesaplayıcı", "calc_label": "Aylık Hukuki Danışmanlık Saati", "calc_unit": " Saat/Ay", "calc_mult": 3500, "calc_suffix": " TL Tahmini Aylık Danışmanlık"
        }
    },
    {
        "slug": "boutique-hotel.html",
        "cat": "lifestyle",
        "photo": PHOTOS["hotel"],
        "bg": "#faf6f0", "surface": "#ffffff", "text": "#0c2340", "muted": "#5b6d82", "accent": "#0284c7", "btn_text": "#ffffff",
        "font_head": "Cormorant Garamond",
        "en": {
            "brand": "AZUREA COVE RESORT", "tag": "Boutique Hotel & Hospitality",
            "title": "Sanctuary Above the Mediterranean.",
            "sub": "Commission-free direct booking engine that turns OTA browsers into high-margin direct hotel reservations.",
            "cta": "Check Availability", "price": "$790",
            "stats": [("0%", "OTA Commission"), ("4.96★", "Guest Satisfaction"), ("32", "Private Pool Suites")],
            "cards": [
                ("Cliffside Infinity Suite — $420/nt", "Private heated plunge pool, sea-facing terrace, and butler service.", PHOTOS["hotel"]),
                ("Aegean Wellness Spa", "Hammam rituals, organic botanical massages, and sunset yoga deck.", PHOTOS["beauty"]),
                ("Sunset Fine Dining", "Fresh catch-of-the-day paired with panoramic coastal views.", PHOTOS["food"]),
            ],
            "calc_title": "Direct Stay & Suite Calculator", "calc_label": "Number of Nights", "calc_unit": " Nights", "calc_mult": 420, "calc_suffix": " Direct Booking Total ($)"
        },
        "tr": {
            "brand": "AZUREA BUTİK OTEL", "tag": "Otel, Villa & Turizm Tesisi",
            "title": "Ege Kıyılarında Huzurlu ve Seçkin Bir Kaçış.",
            "sub": "Aracı sitelere %20 komisyon ödemeden doğrudan WhatsApp ve web üzerinden sıfır komisyonlu rezervasyon alın.",
            "cta": "Müsaitlik Sorgula", "price": "17.900 TL",
            "stats": [("%0", "Aracı Komisyonu"), ("4.96★", "Misafir Memnuniyeti"), ("32", "Özel Havuzlu Süit")],
            "cards": [
                ("Deniz Manzaralı Süit — 8.500 TL/Gece", "Özel ısıtmalı havuz, geniş teras ve serpme kahvaltı dahil.", PHOTOS["hotel"]),
                ("Spa & Wellness Merkezi", "Geleneksel hamam, aromaterapi ve gün batımı yoga alanı.", PHOTOS["beauty"]),
                ("Sahil Restoranı", "Günlük taze deniz ürünleri ve yöresel Ege lezzetleri.", PHOTOS["food"]),
            ],
            "calc_title": "Komisyonsuz Konaklama Hesaplayıcı", "calc_label": "Konaklama Süresi (Gece)", "calc_unit": " Gece", "calc_mult": 8500, "calc_suffix": " TL Doğrudan Rezervasyon"
        }
    },
    {
        "slug": "fitness-wellness.html",
        "cat": "lifestyle",
        "photo": PHOTOS["fitness"],
        "bg": "#09090b", "surface": "#141418", "text": "#fafafa", "muted": "#a1a1aa", "accent": "#a3e635", "btn_text": "#09090b",
        "font_head": "Inter",
        "en": {
            "brand": "KINETIX LAB", "tag": "Fitness Studio & Athletic Club",
            "title": "Train Smarter. Perform Beyond Limits.",
            "sub": "High-energy membership platform for gyms, CrossFit boxes, and pilates studios with live class schedules.",
            "cta": "Claim Free Trial Pass", "price": "$490",
            "stats": [("1,800+", "Active Members"), ("42", "Weekly Studio Classes"), ("1-on-1", "Biometric Coaching")],
            "cards": [
                ("Strength & Conditioning", "Olympic lifting platforms, turf sprint tracks, and metabolic circuits.", PHOTOS["fitness"]),
                ("Reformer Pilates & Mobility", "Small-group posture alignment and core recovery sessions.", PHOTOS["beauty"]),
                ("Recovery & Cold Plunge", "Infrared sauna and contrast hydrotherapy for peak regeneration.", PHOTOS["hotel"]),
            ],
            "calc_title": "Annual Membership Savings", "calc_label": "Months Committed", "calc_unit": " Months", "calc_mult": 79, "calc_suffix": " Total Plan Value ($)"
        },
        "tr": {
            "brand": "KINETIX FITNESS LAB", "tag": "Spor Salonu & Pilates Stüdyosu",
            "title": "Sınırlarını Zorla. Gücünü Yeniden Keşfet.",
            "sub": "Spor salonları, reformer pilates stüdyoları ve personal trainer'lar için deneme dersi toplayan dinamik site.",
            "cta": "Ücretsiz Deneme Dersi Al", "price": "12.900 TL",
            "stats": [("1.800+", "Aktif Üye"), ("42", "Haftalık Grup Dersi"), ("Birebir", "PT Koçluk")],
            "cards": [
                ("Fonksiyonel Antrenman", "Olimpik halter alanları, HIIT parkurları ve performans takibi.", PHOTOS["fitness"]),
                ("Reformer Pilates", "Küçük gruplarla duruş bozukluğu giderme ve esneklik seansları.", PHOTOS["beauty"]),
                ("Vücut Analizi & Beslenme", "Aylık InBody ölçümü ve kişiye özel makro programı.", PHOTOS["medical2"]),
            ],
            "calc_title": "Üyelik Paketi Hesaplayıcı", "calc_label": "Üyelik Süresi (Ay)", "calc_unit": " Ay", "calc_mult": 2400, "calc_suffix": " TL Toplam Üyelik Tutarı"
        }
    },
    {
        "slug": "automotive-luxury.html",
        "cat": "business",
        "photo": PHOTOS["auto"],
        "bg": "#0b0c0e", "surface": "#15171c", "text": "#f8fafc", "muted": "#9ca3af", "accent": "#ef4444", "btn_text": "#ffffff",
        "font_head": "Inter",
        "en": {
            "brand": "APEX MOTORS & DETAIL", "tag": "Automotive Showroom & Detailing",
            "title": "Curated Performance & Ceramic Protection.",
            "sub": "Built for luxury car dealerships, PPF detailing studios, and performance garages to showcase inventory and book bays.",
            "cta": "Explore Inventory", "price": "$590",
            "stats": [("9H", "Ceramic Shield"), ("100%", "Certified History"), ("48h", "PPF Turnaround")],
            "cards": [
                ("Exotic & Luxury Showroom", "Verified low-mileage vehicles with full 140-point inspection reports.", PHOTOS["auto"]),
                ("Self-Healing PPF & Ceramic", "Laser-cut paint protection film with 10-year gloss warranty.", PHOTOS["factory"]),
                ("Performance Tuning", "ECU calibration, forged wheels, and titanium exhaust upgrades.", PHOTOS["saas"]),
            ],
            "calc_title": "Detailing & PPF Package Estimator", "calc_label": "Protection Tier (1=Basic, 5=Full PPF)", "calc_unit": " Tier", "calc_mult": 650, "calc_suffix": " Estimated Service ($)"
        },
        "tr": {
            "brand": "APEX OTO GALERİ & DETAIL", "tag": "Oto Galeri, PPF & Seramik Kaplama",
            "title": "Kusursuz Performans ve Yüzey Koruma Sanatı.",
            "sub": "Lüks oto galeriler, PPF kaplama ve detailing stüdyoları için araç portföyü ve online randevu sistemi.",
            "cta": "Stoktaki Araçları Gör", "price": "15.900 TL",
            "stats": [("10 Yıl", "PPF Garantisi"), ("%100", "Ekspertiz Raporlu"), ("VIP", "Seramik Kaplama")],
            "cards": [
                ("Seçkin Araç Portföyü", "Düşük kilometreli, yetkili servis bakımlı ve garantili araçlar.", PHOTOS["auto"]),
                ("TPU PPF & Seramik Kaplama", "Kendini yenileyen şeffaf koruma filmi ve hidrofobik parlaklık.", PHOTOS["factory"]),
                ("İç Detay & Ozon Sterilizasyon", "Deri bakım, motor koruma ve antibakteriyel kabin temizliği.", PHOTOS["saas"]),
            ],
            "calc_title": "PPF & Seramik Paket Hesaplayıcı", "calc_label": "Koruma Paketi Seviyesi (1-5)", "calc_unit": ". Seviye", "calc_mult": 9500, "calc_suffix": " TL Tahmini Uygulama"
        }
    },
    {
        "slug": "industrial-factory.html",
        "cat": "business",
        "photo": PHOTOS["factory"],
        "bg": "#0f172a", "surface": "#1e293b", "text": "#f8fafc", "muted": "#94a3b8", "accent": "#f59e0b", "btn_text": "#0f172a",
        "font_head": "Inter",
        "en": {
            "brand": "TITANTECH INDUSTRIAL", "tag": "Manufacturing, Automation & Energy",
            "title": "Heavy Engineering & Smart Factory Systems.",
            "sub": "Designed for OEM manufacturers, electrical automation firms, and exporters to capture high-value B2B RFQs.",
            "cta": "Request Technical RFQ", "price": "$590",
            "stats": [("ISO 9001", "Certified Plant"), ("±0.01mm", "CNC Tolerance"), ("34", "Export Countries")],
            "cards": [
                ("PLC & SCADA Automation", "Turnkey factory control panels, HMI interfaces, and predictive maintenance.", PHOTOS["factory"]),
                ("Precision CNC Fabrication", "5-axis aerospace and automotive component mass production.", PHOTOS["saas"]),
                ("Industrial Solar & Power", "High-voltage switchgear, busbar distribution, and energy monitoring.", PHOTOS["corp"]),
            ],
            "calc_title": "Batch Production Quote Estimator", "calc_label": "Production Batch Size (x100 Units)", "calc_unit": "00 Units", "calc_mult": 1400, "calc_suffix": " Estimated Batch Cost ($)"
        },
        "tr": {
            "brand": "TITANTECH ENDÜSTRİ", "tag": "Fabrika, Otomasyon & Makine İmalatı",
            "title": "Akıllı Fabrika Sistemleri ve Ağır Mühendislik.",
            "sub": "Makine imalatçıları, elektrik pano ve otomasyon firmaları için teknik kataloglu ve doğrudan B2B teklif toplayan site.",
            "cta": "Teknik Teklif İste", "price": "15.900 TL",
            "stats": [("ISO 9001", "Kalite Standartı"), ("±0.01mm", "Hassas İmalat"), ("34 Ülke", "İhracat Ağı")],
            "cards": [
                ("PLC & SCADA Otomasyon", "Anahtar teslim elektrik panoları, HMI yazılımı ve hat modernizasyonu.", PHOTOS["factory"]),
                ("Hassas CNC & Metal İşleme", "Seri üretim fason imalat ve kalite kontrol raporlaması.", PHOTOS["saas"]),
                ("Enerji & Kompanzasyon", "Fabrika güç dağıtımı, GES entegrasyonu ve enerji izleme.", PHOTOS["corp"]),
            ],
            "calc_title": "Seri İmalat & Proje Maliyet Tahmini", "calc_label": "Üretim Adedi (x100 Adet)", "calc_unit": "00 Adet", "calc_mult": 22000, "calc_suffix": " TL Tahmini Proje Bedeli"
        }
    },
    {
        "slug": "beauty-skincare.html",
        "cat": "lifestyle",
        "photo": PHOTOS["beauty"],
        "bg": "#fdf8f6", "surface": "#ffffff", "text": "#292524", "muted": "#78716c", "accent": "#be7c6b", "btn_text": "#ffffff",
        "font_head": "Cormorant Garamond",
        "en": {
            "brand": "LUMIÈRE BOTANICALS", "tag": "Beauty Salon & Skincare Brand",
            "title": "Radiant Rituals Rooted in Pure Science.",
            "sub": "Soft editorial aesthetic for beauty studios, laser clinics, and D2C skincare brands to drive bookings and sales.",
            "cta": "Book Your Ritual", "price": "$490",
            "stats": [("100%", "Clean Botanicals"), ("4.9★", "Client Reviews"), ("30 Min", "Express Glow")],
            "cards": [
                ("HydraFacial & Glass Skin", "Deep enzymatic exfoliation and peptide infusion with zero downtime.", PHOTOS["beauty"]),
                ("Botanical Serum Line", "Vitamin C + Niacinamide cold-pressed formulas for daily radiance.", PHOTOS["beauty2"]),
                ("Bridal & Event Styling", "Bespoke skincare prep and luminous editorial makeup artistry.", PHOTOS["hotel"]),
            ],
            "calc_title": "Custom Spa Package Builder", "calc_label": "Number of Treatments Selected", "calc_unit": " Sessions", "calc_mult": 125, "calc_suffix": " Package Total ($)"
        },
        "tr": {
            "brand": "LUMIÈRE GÜZELLİK", "tag": "Güzellik Merkezi & Cilt Bakımı",
            "title": "Bilim ve Doğanın Işıltılı Buluşması.",
            "sub": "Güzellik merkezleri, cilt bakım stüdyoları ve kozmetik markaları için zarif, randevu odaklı dijital vitrin.",
            "cta": "Seans Randevusu Al", "price": "12.900 TL",
            "stats": [("%100", "Onaylı Cihazlar"), ("4.9★", "Danışan Memnuniyeti"), ("VIP", "Kişisel Bakım")],
            "cards": [
                ("Medikal Cilt Bakımı & Hydra", "Gözenek temizliği, leke protokolü ve kolajen yenileme bakımı.", PHOTOS["beauty"]),
                ("Botanik Serum Koleksiyonu", "C Vitamini ve Peptit içerikli günlük bakım ürünleri satışı.", PHOTOS["beauty2"]),
                ("Gelin & Özel Gün Hazırlığı", "Cilt hazırlığı ve profesyonel stüdyo makyaj uygulamaları.", PHOTOS["hotel"]),
            ],
            "calc_title": "Kişisel Bakım Paketi Hesaplayıcı", "calc_label": "Seçilen Seans Sayısı", "calc_unit": " Seans", "calc_mult": 1850, "calc_suffix": " TL Paket Tutarı"
        }
    }
]

def render_demo(ind, lang):
    d = ind[lang]
    is_tr = (lang == "tr")
    back_txt = "← Tüm Web Demolarına Dön" if is_tr else "← Back to Web Studio (12 Demos)"
    live_badge = "CANLI İNTERAKTİF DEMO" if is_tr else "LIVE INTERACTIVE DEMO"
    order_txt = f"Benzerini Yaptır ({d['price']})" if is_tr else f"Order Similar Site ({d['price']})"
    wa_msg = f"Merhaba! {d['brand']} ({d['tag']}) web demosunu inceledim, işletmem için benzer bir site yaptırmak istiyorum." if is_tr else f"Hello! I tested the {d['brand']} ({d['tag']}) live demo and want a similar custom website."
    wa_url = f"https://wa.me/905377029954?text={wa_msg.replace(' ', '%20')}"

    cards_html = ""
    for title, desc, photo in d["cards"]:
        cards_html += f"""
        <div class="feature-card">
          <div class="card-img-wrap">
            <img src="{photo}" alt="{title}" loading="lazy" />
          </div>
          <div class="card-body">
            <h3>{title}</h3>
            <p>{desc}</p>
          </div>
        </div>"""

    stats_html = "".join([
        f'<div class="stat-item"><div class="stat-val">{val}</div><div class="stat-lbl">{lbl}</div></div>'
        for val, lbl in d["stats"]
    ])

    return f"""<!DOCTYPE html>
<html lang="{lang}" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{d['brand']} | {d['tag']} Demo</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg: {ind['bg']};
      --surface: {ind['surface']};
      --text: {ind['text']};
      --muted: {ind['muted']};
      --accent: {ind['accent']};
      --btn-text: {ind['btn_text']};
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Inter', -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      overflow-x: hidden;
    }}
    .demo-bar {{
      background: #090d16;
      color: #f8fafc;
      border-bottom: 1px solid rgba(255,255,255,0.12);
      padding: 10px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 13px;
      position: sticky;
      top: 0;
      z-index: 1000;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .demo-bar a {{ color: #38bdf8; text-decoration: none; font-weight: 600; }}
    .demo-order {{
      background: var(--accent);
      color: var(--btn-text) !important;
      padding: 7px 16px;
      border-radius: 8px;
      font-weight: 700;
    }}
    .container {{ max-width: 1220px; margin: 0 auto; padding: 0 24px; }}
    header {{
      padding: 22px 0;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .brand {{
      font-family: '{ind['font_head']}', serif;
      font-size: 22px;
      font-weight: 700;
      letter-spacing: 0.5px;
    }}
    .btn {{
      background: var(--accent);
      color: var(--btn-text);
      padding: 12px 24px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 14px;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      border: none;
      cursor: pointer;
      transition: transform 0.2s, opacity 0.2s;
    }}
    .btn:hover {{ transform: translateY(-2px); opacity: 0.94; }}
    .hero {{
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      gap: 48px;
      align-items: center;
      padding: 40px 0 72px;
    }}
    .pill {{
      display: inline-block;
      padding: 6px 14px;
      border-radius: 999px;
      background: rgba(128,128,128,0.12);
      border: 1px solid rgba(128,128,128,0.22);
      color: var(--accent);
      font-size: 12px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.8px;
      margin-bottom: 20px;
    }}
    h1 {{
      font-family: '{ind['font_head']}', serif;
      font-size: clamp(34px, 4.6vw, 56px);
      line-height: 1.1;
      margin-bottom: 20px;
    }}
    .hero p {{ color: var(--muted); font-size: 17px; margin-bottom: 30px; max-width: 540px; }}
    .hero-img-box {{
      border-radius: 22px;
      overflow: hidden;
      height: 440px;
      box-shadow: 0 28px 60px rgba(0,0,0,0.28);
      border: 1px solid rgba(128,128,128,0.18);
      position: relative;
    }}
    .hero-img-box img {{
      width: 100%; height: 100%; object-fit: cover; display: block;
    }}
    .stats-row {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
      margin-top: 36px;
      padding-top: 28px;
      border-top: 1px solid rgba(128,128,128,0.2);
    }}
    .stat-val {{ font-size: 26px; font-weight: 800; color: var(--accent); }}
    .stat-lbl {{ font-size: 12.5px; color: var(--muted); }}
    .section {{ padding: 64px 0; }}
    .cards-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 26px;
    }}
    .feature-card {{
      background: var(--surface);
      border: 1px solid rgba(128,128,128,0.16);
      border-radius: 18px;
      overflow: hidden;
      box-shadow: 0 12px 30px rgba(0,0,0,0.06);
      transition: transform 0.25s;
    }}
    .feature-card:hover {{ transform: translateY(-5px); }}
    .card-img-wrap {{ height: 220px; overflow: hidden; }}
    .card-img-wrap img {{ width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s; }}
    .feature-card:hover .card-img-wrap img {{ transform: scale(1.06); }}
    .card-body {{ padding: 24px; }}
    .card-body h3 {{ font-size: 19px; margin-bottom: 8px; }}
    .card-body p {{ color: var(--muted); font-size: 14px; }}
    .calc-panel {{
      background: var(--surface);
      border: 1px solid rgba(128,128,128,0.2);
      border-radius: 24px;
      padding: 44px;
      display: grid;
      grid-template-columns: 1.1fr 0.9fr;
      gap: 40px;
      align-items: center;
      box-shadow: 0 20px 50px rgba(0,0,0,0.08);
    }}
    input[type=range] {{ width: 100%; accent-color: var(--accent); cursor: pointer; margin: 16px 0; }}
    .calc-output {{
      background: rgba(128,128,128,0.08);
      border-radius: 16px;
      padding: 28px;
      text-align: center;
    }}
    .calc-num {{ font-size: 40px; font-weight: 800; color: var(--accent); margin: 8px 0; }}
    footer {{
      border-top: 1px solid rgba(128,128,128,0.16);
      padding: 32px 0;
      text-align: center;
      color: var(--muted);
      font-size: 13px;
    }}
    @media (max-width: 860px) {{
      .hero, .calc-panel {{ grid-template-columns: 1fr; }}
      .hero-img-box {{ height: 300px; }}
    }}
  </style>
</head>
<body>
  <div class="demo-bar">
    <a href="../index.html">{back_txt}</a>
    <span>{live_badge}: <strong>{d['tag']}</strong></span>
    <a href="{wa_url}" target="_blank" class="demo-order">{order_txt}</a>
  </div>

  <div class="container">
    <header>
      <div class="brand">{d['brand']}</div>
      <a href="{wa_url}" target="_blank" class="btn">{d['cta']}</a>
    </header>

    <section class="hero">
      <div>
        <span class="pill">{d['tag']}</span>
        <h1>{d['title']}</h1>
        <p>{d['sub']}</p>
        <a href="#calculator" class="btn">{d['cta']} →</a>
        <div class="stats-row">{stats_html}</div>
      </div>
      <div class="hero-img-box">
        <img src="{d['photo'] if 'photo' in d else ind['photo']}" alt="{d['brand']}" />
      </div>
    </section>

    <section class="section">
      <div class="cards-grid">{cards_html}</div>
    </section>

    <section class="section" id="calculator">
      <div class="calc-panel">
        <div>
          <span class="pill">Interactive Tool</span>
          <h2 style="font-family:'{ind['font_head']}',serif; font-size:32px; margin-bottom:10px;">{d['calc_title']}</h2>
          <p style="color:var(--muted); font-size:15px;">{d['calc_label']}: <strong id="sliderVal" style="color:var(--accent);">5 {d['calc_unit']}</strong></p>
          <input type="range" id="demoRange" min="1" max="25" value="5" oninput="updateCalc()" />
        </div>
        <div class="calc-output">
          <div style="font-size:12px; text-transform:uppercase; letter-spacing:1px; color:var(--muted);">{d['calc_suffix']}</div>
          <div class="calc-num" id="calcResult">{'$' if not is_tr else ''}{(5 * d['calc_mult']):,}{' TL' if is_tr else ''}</div>
          <a href="{wa_url}" target="_blank" class="btn" style="width:100%; justify-content:center; margin-top:14px;">{order_txt}</a>
        </div>
      </div>
    </section>

    <footer>
      © 2026 {d['brand']} • {'GKM Mühendislik & Web Studio' if is_tr else 'Wildlight Web Studio'}
    </footer>
  </div>

  <script>
    function updateCalc() {{
      const v = parseInt(document.getElementById('demoRange').value);
      document.getElementById('sliderVal').textContent = v + ' {d['calc_unit']}';
      const total = v * {d['calc_mult']};
      document.getElementById('calcResult').textContent = ("{'$' if not is_tr else ''}") + total.toLocaleString() + ("{' TL' if is_tr else ''}");
    }}
  </script>
</body>
</html>"""


def render_hub(lang):
    is_tr = (lang == "tr")
    title = "GKM AI Otomasyon & Web Stüdyosu | 12 Sektöre Özel Canlı Sistem" if is_tr else "Wildlight AI Automation & Web Studio | 12 Live Industry Systems"
    h1 = "İşletmeler İçin <span>AI Otomasyon</span>, E-Ticaret &amp; Yüksek Dönüşümlü Web Sistemleri." if is_tr else "AI Workflow Automation, <span>E-Commerce</span> &amp; High-Converting Web Systems."
    sub = "Sadece tasarım değil; sipariş, randevu, teklif ve müşteri takibini otomatikleştiren 12 sektörel canlı sistemi bizzat test edin." if is_tr else "Don't just buy a static site—deploy automated lead capture, e-commerce checkouts, and custom SaaS/ERP panels. Test 12 live prototypes below."
    
    cards = ""
    for ind in INDUSTRIES:
        d = ind[lang]
        cards += f"""
        <div class="demo-card" data-cat="{ind['cat']}">
          <div class="thumb-wrap">
            <img src="{ind['photo']}" alt="{d['brand']}" loading="lazy" />
            <span class="thumb-tag" style="background:{ind['accent']}; color:{ind['btn_text']};">{d['tag']}</span>
          </div>
          <div class="card-content">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
              <h3>{d['brand']}</h3>
              <span class="price-pill">{d['price']}</span>
            </div>
            <p>{d['sub']}</p>
            <a href="demos/{ind['slug']}" class="launch-btn">{'Canlı Demoyu Aç →' if is_tr else 'Launch Live Demo →'}</a>
          </div>
        </div>"""

    return f"""<!DOCTYPE html>
<html lang="{lang}" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{sub}" />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet" />
  <style>
    :root {{ --bg:#050811; --surface:#0c1222; --border:rgba(255,255,255,0.09); --text:#f8fafc; --muted:#94a3b8; --accent:#38bdf8; }}
    * {{ box-sizing:border-box; margin:0; padding:0; }}
    body {{ font-family:'Inter',sans-serif; background:var(--bg); color:var(--text); line-height:1.6; }}
    .container {{ max-width:1260px; margin:0 auto; padding:0 24px; }}
    header {{ padding:22px 0; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--border); flex-wrap:wrap; gap:12px; }}
    .logo {{ font-weight:800; font-size:19px; color:#fff; text-decoration:none; display:flex; align-items:center; gap:10px; }}
    .logo-badge {{ background:linear-gradient(135deg,#38bdf8,#6366f1); padding:4px 10px; border-radius:8px; font-size:13px; }}
    .hero {{ text-align:center; padding:68px 0 42px; max-width:860px; margin:0 auto; }}
    h1 {{ font-family:'Playfair Display',serif; font-size:clamp(34px,5vw,58px); line-height:1.1; margin-bottom:18px; }}
    h1 span {{ background:linear-gradient(135deg,#38bdf8,#a5b4fc,#fbbf24); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }}
    .hero p {{ color:var(--muted); font-size:17px; margin-bottom:28px; }}
    .filters {{ display:flex; justify-content:center; gap:10px; margin-bottom:36px; flex-wrap:wrap; }}
    .f-btn {{ background:var(--surface); color:var(--muted); border:1px solid var(--border); padding:9px 20px; border-radius:999px; font-weight:600; font-size:13px; cursor:pointer; }}
    .f-btn.active {{ background:var(--accent); color:#050811; border-color:var(--accent); }}
    .grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(330px, 1fr)); gap:26px; padding-bottom:80px; }}
    .demo-card {{ background:var(--surface); border:1px solid var(--border); border-radius:18px; overflow:hidden; display:flex; flex-direction:column; transition:transform 0.25s, border-color 0.25s; }}
    .demo-card:hover {{ transform:translateY(-5px); border-color:rgba(56,189,248,0.5); }}
    .thumb-wrap {{ height:210px; position:relative; overflow:hidden; }}
    .thumb-wrap img {{ width:100%; height:100%; object-fit:cover; transition:transform 0.4s; }}
    .demo-card:hover .thumb-wrap img {{ transform:scale(1.06); }}
    .thumb-tag {{ position:absolute; bottom:12px; left:12px; font-size:11px; font-weight:700; padding:5px 10px; border-radius:6px; text-transform:uppercase; }}
    .card-content {{ padding:22px; flex:1; display:flex; flex-direction:column; }}
    .card-content h3 {{ font-size:18px; font-weight:700; }}
    .price-pill {{ font-size:12px; font-weight:700; color:#34d399; background:rgba(16,185,129,0.12); padding:3px 9px; border-radius:6px; }}
    .card-content p {{ color:var(--muted); font-size:13.5px; margin:8px 0 20px; flex:1; }}
    .launch-btn {{ display:block; text-align:center; background:linear-gradient(135deg,#38bdf8,#6366f1); color:#fff; text-decoration:none; padding:12px; border-radius:10px; font-weight:700; font-size:14px; }}
    .wa-btn {{ background:#10b981; color:#fff; padding:10px 20px; border-radius:10px; text-decoration:none; font-weight:700; font-size:13.5px; }}
    footer {{ border-top:1px solid var(--border); padding:32px 0; text-align:center; color:var(--muted); font-size:13px; }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <a href="index.html" class="logo"><span class="logo-badge">W</span> {'GKM Web & Yazılım Stüdyosu' if is_tr else 'Wildlight Web Studio'}</a>
      <div style="display:flex; gap:12px; align-items:center; flex-wrap:wrap;">
        <a href="https://gokmen07.gumroad.com/l/krvuxu" target="_blank" rel="noopener" style="background:rgba(56,189,248,0.14); border:1px solid rgba(56,189,248,0.4); color:#38bdf8; padding:10px 16px; border-radius:10px; text-decoration:none; font-weight:700; font-size:13px;">{'Ücretsiz Şablon İndir ($0+)' if is_tr else 'Free B2B Template ($0+)'}</a>
        <a href="https://gokmen07.gumroad.com/l/feugbt" target="_blank" rel="noopener" style="background:linear-gradient(135deg,#f59e0b,#d97706); color:#050811; padding:10px 18px; border-radius:10px; text-decoration:none; font-weight:800; font-size:13px;">{'12 Şablon Kaynak Kodu Al ($49)' if is_tr else 'Buy All 12 Templates ($49)'}</a>
        <a href="https://wa.me/905377029954" target="_blank" class="wa-btn">{'WhatsApp Teklif Hattı' if is_tr else 'WhatsApp Direct Desk'}</a>
      </div>
    </header>

    <section class="hero">
      <h1>{h1}</h1>
      <p>{sub}</p>
      <div class="filters">
        <button class="f-btn active" onclick="filterDemos('all', this)">{'Tümü (12 Sektör)' if is_tr else 'All Industries (12)'}</button>
        <button class="f-btn" onclick="filterDemos('business', this)">{'Kurumsal & B2B' if is_tr else 'Corporate & B2B'}</button>
        <button class="f-btn" onclick="filterDemos('ecommerce', this)">{'E-Ticaret & Admin' if is_tr else 'E-Commerce & SaaS'}</button>
        <button class="f-btn" onclick="filterDemos('lifestyle', this)">{'Sağlık, Turizm & Yaşam' if is_tr else 'Medical & Lifestyle'}</button>
      </div>
    </section>

    <div class="grid" id="demoGrid">{cards}</div>

    <footer>
      © 2026 {'GKM Mühendislik & Web Stüdyosu' if is_tr else 'Wildlight Web & Software Studio'} • gomoto253@gmail.com • +90 537 702 99 54
    </footer>
  </div>

  <script>
    function filterDemos(cat, btn) {{
      document.querySelectorAll('.f-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.querySelectorAll('.demo-card').forEach(c => {{
        c.style.display = (cat === 'all' || c.dataset.cat === cat) ? 'flex' : 'none';
      }});
    }}
  </script>
</body>
</html>"""


def render_outreach(lang):
    is_tr = (lang == "tr")
    base_url = "https://muhendislik.gkmelektrik.com/web-tasarim/demos/" if is_tr else "https://gokmen-54.github.io/wildlight-backdrops/web-studio/demos/"
    options = "".join([f'<option value="{ind["slug"]}" data-tag="{ind[lang]["tag"]}">{ind[lang]["tag"]} — {ind[lang]["brand"]}</option>' for ind in INDUSTRIES])
    default_biz = '"İşletmeniz"' if is_tr else '"your team"'
    msg_expr = (
        '`Merhaba ${biz} ekibi,\\n\\nWeb sitenizi mobilde incelerken müşteri dönüşümünü ve hızını etkileyen birkaç kritik detay fark ettim. Sizin sektörünüze (${tag}) özel çalışan, otomatik teklif/randevu toplayan canlı bir önizleme hazırladım:\\n\\n👉 Canlı Demo: ${link}\\n\\nİsterseniz mevcut siteniz için 60 saniyelik ücretsiz iyileştirme özetini de paylaşabilirim.`'
        if is_tr else
        '`Hi ${biz} team,\\n\\nI noticed a couple of mobile speed and conversion gaps on your current website while browsing. I put together a live interactive prototype tailored for ${tag} with built-in lead/booking automation:\\n\\n👉 Live Interactive Demo: ${link}\\n\\nHappy to send over a quick 60-second audit showing how this can lift your inbound inquiries—want me to share it?`'
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{'Müşteri Teklif & Outreach Üretici' if is_tr else 'Client Pitch & Outreach Generator'}</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet" />
  <style>
    body {{ font-family:'Inter',sans-serif; background:#050811; color:#f8fafc; margin:0; padding:32px 20px; }}
    .wrap {{ max-width:760px; margin:0 auto; background:#0c1222; border:1px solid rgba(255,255,255,0.1); border-radius:20px; padding:32px; }}
    h1 {{ font-size:24px; margin-bottom:8px; }}
    p {{ color:#94a3b8; font-size:14px; margin-bottom:24px; }}
    label {{ display:block; font-size:13px; font-weight:600; margin:14px 0 6px; color:#cbd5e1; }}
    select, input, textarea {{ width:100%; padding:12px; border-radius:10px; background:#050811; border:1px solid rgba(255,255,255,0.14); color:#fff; font-size:14px; }}
    .btn {{ background:linear-gradient(135deg,#38bdf8,#6366f1); color:#fff; border:none; padding:12px 20px; border-radius:10px; font-weight:700; cursor:pointer; margin-top:16px; }}
    a.back {{ color:#38bdf8; text-decoration:none; font-size:13px; font-weight:600; }}
  </style>
</head>
<body>
  <div class="wrap">
    <a href="index.html" class="back">← {'Demolara Dön' if is_tr else 'Back to Demos'}</a>
    <h1 style="margin-top:14px;">{'🎯 2 Adımlı Müşteri Teklif & Demo Gönderici' if is_tr else '🎯 2-Step Client Outreach Pitch Generator'}</h1>
    <p>{'Web sitesi eski veya mobil uyumsuz bir işletme bulduğunuzda, sektörünü seçip anında canlı demo linkli ilk mesajı kopyalayın.' if is_tr else 'Find a business with an outdated or slow website, pick their industry, and generate a high-converting 3-line audit message with a live demo.'}</p>
    <label>{'Hedef İşletme Adı' if is_tr else 'Prospect Company Name'}</label>
    <input id="biz" placeholder="{'Örn: Yıldız Diş Kliniği' if is_tr else 'e.g. Apex Dental Clinic'}" oninput="gen()" />
    <label>{'Sektör & Canlı Demo Seç' if is_tr else 'Select Industry Live Demo'}</label>
    <select id="ind" onchange="gen()">{options}</select>
    <label>{'Hazır Mesaj (Kopyala & WhatsApp / E-posta / LinkedIn ile Gönder)' if is_tr else 'Ready-to-Send Pitch (Copy & Send via Email / LinkedIn / WhatsApp)'}</label>
    <textarea id="out" rows="8"></textarea>
    <button class="btn" onclick="copyOut()">{'Mesajı Kopyala' if is_tr else 'Copy Message'}</button>
  </div>
  <script>
    function gen() {{
      const biz = document.getElementById('biz').value.trim() || {default_biz};
      const sel = document.getElementById('ind');
      const slug = sel.value;
      const tag = sel.options[sel.selectedIndex].dataset.tag;
      const link = "{base_url}" + slug;
      const msg = {msg_expr};
      document.getElementById('out').value = msg;
    }}
    function copyOut() {{
      navigator.clipboard.writeText(document.getElementById('out').value);
      alert('{'Kopyalandı!' if is_tr else 'Copied!'}');
    }}
    gen();
  </script>
</body>
</html>"""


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
    print(f"[+] Built 12 {lang.upper()} demos + hub + outreach in {target_dir}")


if __name__ == "__main__":
    build_edition(BASE_DIR, "en")
    build_edition(GKM_DIR, "tr")

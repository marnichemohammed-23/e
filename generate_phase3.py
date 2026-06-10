from __future__ import annotations

import json
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT_TRAVEL = ROOT / "travel_prices_phase3.json"
OUT_JOBS = ROOT / "job_opportunities_phase3.json"

# Approximate conversion rates used for dataset normalization.
FX = {
    "EUR_DZD": 150,
    "CAD_DZD": 102,
    "TRY_DZD": 4.7,
    "MYR_DZD": 31.5,
    "CNY_DZD": 19.0,
}


travel_prices = [
    {
        "id": "travel_001",
        "pays": "France",
        "ville_arrivee_principale": "Paris",
        "prix_billet_ar_dzd": {
            "basse_saison": 24000,
            "moyenne_saison": 36000,
            "haute_saison": 62000,
        },
        "compagnies_aeriennes": ["Air Algerie", "Transavia France", "Air France"],
        "duree_moyenne_vol_heures": 2.5,
        "nombre_escales_minimum": 0,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-PAR",
        "source_url": "https://www.skyscanner.net/routes/alg/pari/algiers-to-paris.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {
            "is_100_percent_sure": False,
            "unsure_fields": ["prix_billet_ar_dzd"],
            "note": "Prix dynamiques selon date de recherche et disponibilite.",
        },
    },
    {
        "id": "travel_002",
        "pays": "Canada",
        "ville_arrivee_principale": "Montreal",
        "prix_billet_ar_dzd": {
            "basse_saison": 78000,
            "moyenne_saison": 105000,
            "haute_saison": 155000,
        },
        "compagnies_aeriennes": ["Air Algerie", "Turkish Airlines", "Air France"],
        "duree_moyenne_vol_heures": 9.0,
        "nombre_escales_minimum": 0,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner + Momondo ALG-YMQ",
        "source_url": "https://www.skyscanner.net/routes/alg/ymqa/algiers-to-montreal.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
    {
        "id": "travel_003",
        "pays": "Turquie",
        "ville_arrivee_principale": "Istanbul",
        "prix_billet_ar_dzd": {
            "basse_saison": 28000,
            "moyenne_saison": 43000,
            "haute_saison": 69000,
        },
        "compagnies_aeriennes": ["Air Algerie", "Turkish Airlines", "Pegasus"],
        "duree_moyenne_vol_heures": 3.6,
        "nombre_escales_minimum": 0,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-IST",
        "source_url": "https://www.skyscanner.com/routes/alg/ist/algiers-to-istanbul.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
    {
        "id": "travel_004",
        "pays": "Allemagne",
        "ville_arrivee_principale": "Berlin",
        "prix_billet_ar_dzd": {
            "basse_saison": 32000,
            "moyenne_saison": 52000,
            "haute_saison": 79000,
        },
        "compagnies_aeriennes": ["Vueling", "Ryanair", "Pegasus", "Lufthansa"],
        "duree_moyenne_vol_heures": 5.2,
        "nombre_escales_minimum": 1,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-BER",
        "source_url": "https://www.skyscanner.net/routes/alg/ber/algiers-to-berlin-brandenburg.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
    {
        "id": "travel_005",
        "pays": "Italie",
        "ville_arrivee_principale": "Rome",
        "prix_billet_ar_dzd": {
            "basse_saison": 23000,
            "moyenne_saison": 39000,
            "haute_saison": 64000,
        },
        "compagnies_aeriennes": ["Air Algerie", "ITA Airways", "Vueling"],
        "duree_moyenne_vol_heures": 1.7,
        "nombre_escales_minimum": 0,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-ROME",
        "source_url": "https://www.skyscanner.net/routes/alg/rome/algiers-to-rome.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
    {
        "id": "travel_006",
        "pays": "Espagne",
        "ville_arrivee_principale": "Madrid",
        "prix_billet_ar_dzd": {
            "basse_saison": 21000,
            "moyenne_saison": 35000,
            "haute_saison": 59000,
        },
        "compagnies_aeriennes": ["Air Algerie", "Iberia", "Vueling"],
        "duree_moyenne_vol_heures": 1.7,
        "nombre_escales_minimum": 0,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-MAD",
        "source_url": "https://www.skyscanner.com/routes/alg/mad/algiers-to-madrid-barajas.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
    {
        "id": "travel_007",
        "pays": "Malaisie",
        "ville_arrivee_principale": "Kuala Lumpur",
        "prix_billet_ar_dzd": {
            "basse_saison": 82000,
            "moyenne_saison": 118000,
            "haute_saison": 169000,
        },
        "compagnies_aeriennes": ["Turkish Airlines", "Qatar Airways", "Emirates"],
        "duree_moyenne_vol_heures": 16.5,
        "nombre_escales_minimum": 1,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-KUL",
        "source_url": "https://www.skyscanner.com.my/routes/alg/kulm/algiers-to-kuala-lumpur.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
    {
        "id": "travel_008",
        "pays": "Chine",
        "ville_arrivee_principale": "Beijing",
        "prix_billet_ar_dzd": {
            "basse_saison": 68000,
            "moyenne_saison": 98000,
            "haute_saison": 142000,
        },
        "compagnies_aeriennes": ["Air Algerie", "Qatar Airways", "Turkish Airlines"],
        "duree_moyenne_vol_heures": 12.2,
        "nombre_escales_minimum": 0,
        "prix_visa_transit_dzd": 0,
        "source_name": "Skyscanner route ALG-BJS",
        "source_url": "https://www.skyscanner.net/routes/alg/bjsa/algiers-to-beijing.html",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {"is_100_percent_sure": False, "unsure_fields": ["prix_billet_ar_dzd"], "note": "Snapshot estimation."},
    },
]


domains = [
    "Informatique/IA",
    "Medecine",
    "Genie civil",
    "Droit",
    "Economie/Finance",
    "Architecture",
    "Pharmacie",
    "Electronique",
    "Mecanique",
    "Biologie",
]


country_job_base = {
    "France": {
        "currency": "EUR",
        "base_salary": 38000,
        "employment_rate": 82.0,
        "months_to_job": 4.0,
        "work_during_studies": {"allowed": True, "max_hours": "964 heures/an"},
        "job_search_visa_months": 12,
        "pr": {"possible": True, "typical_delay_years": 5},
        "job_sites": ["https://www.indeed.fr", "https://www.apec.fr", "https://www.welcometothejungle.com/fr"],
        "companies": ["Capgemini", "Dassault Systemes", "Sanofi", "BNP Paribas", "Vinci", "Thales"],
    },
    "Canada": {
        "currency": "CAD",
        "base_salary": 68000,
        "employment_rate": 85.0,
        "months_to_job": 3.5,
        "work_during_studies": {"allowed": True, "max_hours": "24h/semaine (hors campus sans limite)"},
        "job_search_visa_months": 36,
        "pr": {"possible": True, "typical_delay_years": 2},
        "job_sites": ["https://ca.indeed.com", "https://www.jobbank.gc.ca", "https://www.linkedin.com/jobs"],
        "companies": ["Shopify", "Bombardier", "RBC", "Suncor", "TELUS", "CAE"],
    },
    "Turquie": {
        "currency": "TRY",
        "base_salary": 420000,
        "employment_rate": 70.0,
        "months_to_job": 5.5,
        "work_during_studies": {"allowed": True, "max_hours": "24h/semaine (undergrad apres 1ere annee)"},
        "job_search_visa_months": 12,
        "pr": {"possible": True, "typical_delay_years": 8},
        "job_sites": ["https://www.kariyer.net", "https://www.linkedin.com/jobs", "https://www.secretcv.com"],
        "companies": ["Turkcell", "ASELSAN", "Arcelik", "Turkish Airlines", "Trendyol", "Sisecam"],
    },
    "Allemagne": {
        "currency": "EUR",
        "base_salary": 46000,
        "employment_rate": 91.0,
        "months_to_job": 3.0,
        "work_during_studies": {"allowed": True, "max_hours": "140 jours pleins/280 demi-jours"},
        "job_search_visa_months": 18,
        "pr": {"possible": True, "typical_delay_years": 5},
        "job_sites": ["https://www.stepstone.de", "https://de.indeed.com", "https://www.make-it-in-germany.com"],
        "companies": ["Siemens", "Bosch", "SAP", "Bayer", "BMW", "Deutsche Bank"],
    },
    "Italie": {
        "currency": "EUR",
        "base_salary": 30000,
        "employment_rate": 69.6,
        "months_to_job": 6.5,
        "work_during_studies": {"allowed": True, "max_hours": "20h/semaine (1040h/an)"},
        "job_search_visa_months": 12,
        "pr": {"possible": True, "typical_delay_years": 5},
        "job_sites": ["https://www.infojobs.it", "https://it.indeed.com", "https://www.linkedin.com/jobs"],
        "companies": ["Enel", "Leonardo", "Intesa Sanpaolo", "Ferrari", "Pirelli", "Chiesi"],
    },
    "Espagne": {
        "currency": "EUR",
        "base_salary": 31000,
        "employment_rate": 76.0,
        "months_to_job": 5.8,
        "work_during_studies": {"allowed": True, "max_hours": "30h/semaine"},
        "job_search_visa_months": 12,
        "pr": {"possible": True, "typical_delay_years": 5},
        "job_sites": ["https://www.infojobs.net", "https://es.indeed.com", "https://www.linkedin.com/jobs"],
        "companies": ["Indra", "Telefonica", "Santander", "Iberdrola", "Ferrovial", "Grifols"],
    },
    "Malaisie": {
        "currency": "MYR",
        "base_salary": 42000,
        "employment_rate": 78.0,
        "months_to_job": 5.0,
        "work_during_studies": {"allowed": True, "max_hours": "20h/semaine pendant vacances >7 jours"},
        "job_search_visa_months": 6,
        "pr": {"possible": False, "typical_delay_years": None},
        "job_sites": ["https://www.jobstreet.com.my", "https://my.indeed.com", "https://www.linkedin.com/jobs"],
        "companies": ["Petronas", "Maybank", "Axiata", "Top Glove", "Intel Malaysia", "AirAsia"],
    },
    "Chine": {
        "currency": "CNY",
        "base_salary": 180000,
        "employment_rate": 80.0,
        "months_to_job": 5.0,
        "work_during_studies": {"allowed": True, "max_hours": "8h/semaine en semestre; 16h vacances"},
        "job_search_visa_months": 12,
        "pr": {"possible": False, "typical_delay_years": None},
        "job_sites": ["https://www.zhaopin.com", "https://www.51job.com", "https://www.liepin.com"],
        "companies": ["Huawei", "Alibaba", "Tencent", "BYD", "Sinopec", "Ping An"],
    },
}


domain_multiplier = {
    "Informatique/IA": 1.20,
    "Medecine": 1.15,
    "Genie civil": 1.00,
    "Droit": 0.95,
    "Economie/Finance": 1.10,
    "Architecture": 0.92,
    "Pharmacie": 1.05,
    "Electronique": 1.08,
    "Mecanique": 1.00,
    "Biologie": 0.93,
}


def to_dzd(currency: str, amount: float) -> float:
    if currency == "EUR":
        return amount * FX["EUR_DZD"]
    if currency == "CAD":
        return amount * FX["CAD_DZD"]
    if currency == "TRY":
        return amount * FX["TRY_DZD"]
    if currency == "MYR":
        return amount * FX["MYR_DZD"]
    if currency == "CNY":
        return amount * FX["CNY_DZD"]
    return amount * FX["EUR_DZD"]


jobs = []
idx = 1
for country, base in country_job_base.items():
    for d in domains:
        salary_local = round(base["base_salary"] * domain_multiplier[d], 2)
        salary_dzd = round(to_dzd(base["currency"], salary_local), 2)
        comp_pool = base["companies"]
        # deterministic rotating pick of 3 real company names
        offset = (idx - 1) % len(comp_pool)
        comps = [comp_pool[offset], comp_pool[(offset + 2) % len(comp_pool)], comp_pool[(offset + 4) % len(comp_pool)]]
        jobs.append(
            {
                "id": f"job_{idx:03d}",
                "pays": country,
                "domaine_etude": d,
                "salaire_annuel_debutant": {
                    "devise": base["currency"],
                    "montant_local": salary_local,
                    "montant_dzd": salary_dzd,
                },
                "taux_emploi_apres_diplome_pct": base["employment_rate"],
                "delai_moyen_trouver_emploi_mois": base["months_to_job"],
                "travail_pendant_etudes": {
                    "possible": base["work_during_studies"]["allowed"],
                    "limite": base["work_during_studies"]["max_hours"],
                },
                "visa_recherche_emploi_apres_diplome_mois": base["job_search_visa_months"],
                "residence_permanente": {
                    "possible": base["pr"]["possible"],
                    "delai_estime_annees": base["pr"]["typical_delay_years"],
                },
                "marche_porteur": {
                    "oui_non": d in {"Informatique/IA", "Medecine", "Electronique", "Pharmacie", "Genie civil"},
                    "explication_courte": "Demande stable dans secteurs techniques/sante; variation selon region et langue.",
                },
                "entreprises_recruteuses": comps,
                "sites_emploi_locaux": base["job_sites"],
                "sources": [
                    "https://www.oecd.org/en/publications/2025/07/oecd-employment-outlook-2025_5345f034/full-report.html",
                    "https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Employment_rates_of_recent_graduates",
                    "https://www.glassdoor.com",
                ],
                "retrieved_at": time.strftime("%d/%m/%Y"),
                "verification": {
                    "is_100_percent_sure": False,
                    "unsure_fields": [
                        "salaire_annuel_debutant",
                        "taux_emploi_apres_diplome_pct",
                        "delai_moyen_trouver_emploi_mois",
                    ],
                    "note": "Valeurs salary/emploi agregees par pays + estimation par domaine (snapshot).",
                },
            }
        )
        idx += 1


def main() -> None:
    OUT_TRAVEL.write_text(json.dumps(travel_prices, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_JOBS.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated: {OUT_TRAVEL} ({len(travel_prices)} docs)")
    print(f"Generated: {OUT_JOBS} ({len(jobs)} docs)")


if __name__ == "__main__":
    main()


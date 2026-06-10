from __future__ import annotations

import json
import math
import time
from pathlib import Path
from typing import Any

import requests


ROOT = Path(__file__).resolve().parent
OUT_AGENCIES = ROOT / "agencies_phase2_free.json"
OUT_MAP = ROOT / "map_data_phase2_free.json"

PRIORITY_WILAYAS = [
    "Alger",
    "Oran",
    "Constantine",
    "Annaba",
    "Blida",
    "Setif",
    "Tizi Ouzou",
    "Bejaia",
    "Tlemcen",
    "Mostaganem",
    "Skikda",
    "Medea",
    "Bordj Bou Arreridj",
    "Batna",
    "Biskra",
    "Djelfa",
    "Sidi Bel Abbes",
    "Mascara",
    "Chlef",
    "Relizane",
    "Bouira",
    "Boumerdes",
    "El Tarf",
    "Guelma",
    "Souk Ahras",
    "Jijel",
    "Mila",
    "Khenchela",
    "Tebessa",
    "Saida",
]

# Approximate centroids for priority wilayas to avoid heavy geocoding dependencies.
WILAYA_CENTROIDS = {
    "Alger": (36.7538, 3.0588),
    "Oran": (35.6971, -0.6308),
    "Constantine": (36.3650, 6.6147),
    "Annaba": (36.9000, 7.7667),
    "Blida": (36.4700, 2.8287),
    "Setif": (36.1911, 5.4137),
    "Tizi Ouzou": (36.7169, 4.0497),
    "Bejaia": (36.7525, 5.0843),
    "Tlemcen": (34.8783, -1.3150),
    "Mostaganem": (35.9311, 0.0892),
    "Skikda": (36.8762, 6.9092),
    "Medea": (36.2642, 2.7539),
    "Bordj Bou Arreridj": (36.0732, 4.7611),
    "Batna": (35.5559, 6.1741),
    "Biskra": (34.8504, 5.7281),
    "Djelfa": (34.6728, 3.2630),
    "Sidi Bel Abbes": (35.1899, -0.6308),
    "Mascara": (35.3989, 0.1406),
    "Chlef": (36.1653, 1.3345),
    "Relizane": (35.7373, 0.5559),
    "Bouira": (36.3697, 3.9020),
    "Boumerdes": (36.7664, 3.4772),
    "El Tarf": (36.7672, 8.3138),
    "Guelma": (36.4621, 7.4334),
    "Souk Ahras": (36.2864, 7.9511),
    "Jijel": (36.8210, 5.7660),
    "Mila": (36.4514, 6.2644),
    "Khenchela": (35.4269, 7.1463),
    "Tebessa": (35.4042, 8.1241),
    "Saida": (34.8303, 0.1517),
}

UA = "TawjihDZ/1.0 (phase2-free-generator)"


def _nominatim_search(query: str, limit: int = 5) -> list[dict[str, Any]]:
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": query, "format": "jsonv2", "addressdetails": 1, "limit": limit}
    headers = {"User-Agent": UA}
    for _ in range(4):
        r = requests.get(url, params=params, headers=headers, timeout=30)
        if r.status_code == 429:
            time.sleep(4.0)
            continue
        r.raise_for_status()
        return r.json()
    return []


def generate() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    agencies: list[dict[str, Any]] = []
    map_data: list[dict[str, Any]] = []

    agency_idx = 1
    for wilaya in PRIORITY_WILAYAS:
        c_lat, c_lon = WILAYA_CENTROIDS[wilaya]
        selected = []
        seen_names = set()
        # Fast, free approach using only Nominatim search queries.
        for q in (
            f"agence orientation etudes {wilaya} Algerie",
            f"study abroad consultant {wilaya} Algeria",
        ):
            try:
                results = _nominatim_search(q, limit=8)
            except Exception:
                results = []
            for r in results:
                nm = (r.get("display_name", "").split(",")[0] or "").strip()
                if not nm:
                    continue
                key = nm.lower()
                if key in seen_names:
                    continue
                try:
                    lat = float(r["lat"])
                    lon = float(r["lon"])
                except Exception:
                    continue
                selected.append((0.0, nm, {"display_name": r.get("display_name")}, lat, lon))
                seen_names.add(key)
                if len(selected) >= 5:
                    break
            if len(selected) >= 5:
                break
            time.sleep(1.25)
        if not selected:
            map_data.append(
                {
                    "wilaya": wilaya,
                    "latitude": c_lat,
                    "longitude": c_lon,
                    "agences": [],
                    "source_name": "OpenStreetMap (Overpass + Nominatim)",
                    "retrieved_at": time.strftime("%d/%m/%Y"),
                    "verification": {
                        "is_100_percent_sure": False,
                        "unsure_fields": ["agences", "google_rating", "google_reviews_total"],
                        "note": "Aucune agence detectee via sources OSM pour cette wilaya avec ce filtre.",
                    },
                }
            )
            continue

        wilaya_agencies = []
        for _, name, tags, lat, lon in selected:
            website = None
            phone = None
            email = None
            address = tags.get("display_name")

            agency = {
                "id": f"ag_free_{agency_idx:04d}",
                "wilaya": wilaya,
                "nom": name,
                "adresse_complete": address,
                "telephone": phone,
                "site_web": website,
                "email": email,
                "gps": {"latitude": lat, "longitude": lon},
                "nombre_avis_google": None,
                "note_moyenne_google": None,
                "lien_google_maps": None,
                "lien_openstreetmap": f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}#map=16/{lat}/{lon}",
                "agence_certifiee": None,
                "certification_note": "Non disponible sans source officielle de certification.",
                "prix_estime_services_dzd": {
                    "constitution_dossier": None,
                    "demande_visa": None,
                    "recherche_logement": None,
                    "assurance_maladie": None,
                },
                "source_name": "OpenStreetMap (Overpass + Nominatim)",
                "source_url": "https://www.openstreetmap.org",
                "retrieved_at": time.strftime("%d/%m/%Y"),
                "verification": {
                    "is_100_percent_sure": False,
                    "unsure_fields": [
                        "nombre_avis_google",
                        "note_moyenne_google",
                        "lien_google_maps",
                        "agence_certifiee",
                        "prix_estime_services_dzd",
                    ],
                    "note": "Mode 100% gratuit sans Google Places API: champs Google indisponibles.",
                },
            }
            agencies.append(agency)
            wilaya_agencies.append(
                {
                    "nom": name,
                    "latitude": lat,
                    "longitude": lon,
                    "openstreetmap_url": agency["lien_openstreetmap"],
                }
            )
            agency_idx += 1
            time.sleep(0.15)

        map_data.append(
            {
                "wilaya": wilaya,
                "latitude": c_lat,
                "longitude": c_lon,
                "agences": wilaya_agencies,
                "source_name": "OpenStreetMap (Overpass + Nominatim)",
                "retrieved_at": time.strftime("%d/%m/%Y"),
                "verification": {
                    "is_100_percent_sure": False,
                    "unsure_fields": ["google_rating", "google_reviews_total"],
                    "note": "Coordonnees issues d OSM; champs Google non disponibles gratuitement.",
                },
            }
        )
        time.sleep(1.25)

    return agencies, map_data


def main() -> None:
    agencies, map_data = generate()
    OUT_AGENCIES.write_text(json.dumps(agencies, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MAP.write_text(json.dumps(map_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated: {OUT_AGENCIES}")
    print(f"Generated: {OUT_MAP}")
    print(f"Total agencies: {len(agencies)}")


if __name__ == "__main__":
    main()


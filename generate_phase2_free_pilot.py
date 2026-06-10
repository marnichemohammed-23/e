from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import requests


ROOT = Path(__file__).resolve().parent
OUT_AGENCIES = ROOT / "agencies_phase2_free_pilot.json"
OUT_MAP = ROOT / "map_data_phase2_free_pilot.json"
UA = "TawjihDZ/1.0 (phase2-free-pilot)"


PILOT_AGENCIES = [
    {
        "wilaya": "Alger",
        "nom": "All Ways Travel",
        "adresse": "212 Bois des Cars II, Dely Ibrahim, Alger, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/428e1817e8793512fe9a6cfdf20d979b/all-ways-travel",
    },
    {
        "wilaya": "Alger",
        "nom": "Mili Voyages Algerie",
        "adresse": "16 Rue Didouche Mourad, Alger Centre, Alger, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/f3633408adc4dc477955b2eca4c4c9af/mili-voyages-algerie",
    },
    {
        "wilaya": "Alger",
        "nom": "Najah Travel Agency",
        "adresse": "Cite 416 logements AADL, Les Eucalyptus, Alger, Algerie",
        "source_url": "https://pagesjaunes-dz.com/Companies/detail/9c2e9e7eaffffd9a35a9f6112689705e/najah-travel-agency",
    },
    {
        "wilaya": "Oran",
        "nom": "Oran Voyages",
        "adresse": "10 Rue Mimoun Abdessalam, Oran, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/cfae31c0ae24e669e92ed186beb97a6a/oran-voyages",
    },
    {
        "wilaya": "Oran",
        "nom": "Azur Voyages",
        "adresse": "64 Rue Hamamouche Abed, Oran, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/e2db9854743a9d06e5758a875566c031/azur-voyages",
    },
    {
        "wilaya": "Oran",
        "nom": "TVA Touring Voyages Algerie",
        "adresse": "24 Rue Mohamed Boudiaf, Oran, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/index.php?zone_quoi=TOURING+VOYAGE+A",
    },
    {
        "wilaya": "Constantine",
        "nom": "Lotus Travel",
        "adresse": "Cite Ali Mendjeli, Constantine, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/32b70cbf3db8cc547c5b10ac5a1430a1/lotus-travel",
    },
    {
        "wilaya": "Constantine",
        "nom": "Alfa Tour",
        "adresse": "4 Rue Merzoug Abdelhamid, Constantine, Algerie",
        "source_url": "http://voyage-dz.com/constantine.html",
    },
    {
        "wilaya": "Constantine",
        "nom": "Bridge Travel",
        "adresse": "Cite Merabet Khoudir BT1, Constantine, Algerie",
        "source_url": "http://voyage-dz.com/constantine.html",
    },
    {
        "wilaya": "Annaba",
        "nom": "La Bonoise Voyages",
        "adresse": "Rue Ibn Khaldoun n17, Annaba, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/a997cf1c36a311b07fecfa375c7ab8ac/la-bonoise-voyages",
    },
    {
        "wilaya": "Annaba",
        "nom": "Hyppone Tours",
        "adresse": "Centre d affaires Mediterraneen CAM, Annaba, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies?page=1&zone_ou=&zone_qui=&zone_quoi=Voyages",
    },
    {
        "wilaya": "Annaba",
        "nom": "Lyes Tours",
        "adresse": "Annaba, Algerie",
        "source_url": "https://www.pagesmaghreb.com/entreprise/lyes-tours-171887/annaba-5/algerie",
    },
    {
        "wilaya": "Setif",
        "nom": "Agence Zoghbi Voyages",
        "adresse": "Boulevard des Entrepreneurs, Setif, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/1d5e5caf9967e1e78c82cb7ef63f0e40/agence-zoghbi-voyages",
    },
    {
        "wilaya": "Setif",
        "nom": "Costa Voyages",
        "adresse": "10 Rue Rekhaif Ali, Setif, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/9f53e3b12dfa5dfb235155b484f551c9/costa-voyages",
    },
    {
        "wilaya": "Setif",
        "nom": "Anissa Tours",
        "adresse": "5 Rue Freres Hebbeche, Setif, Algerie",
        "source_url": "https://www.pagesjaunes-dz.com/Companies/detail/598e5f90c19a8a358922e7d7f9f9e726/anissa-tours",
    },
]

WILAYA_CAPITAL_COORDS = {
    "Alger": (36.7538, 3.0588),
    "Oran": (35.6971, -0.6308),
    "Constantine": (36.3650, 6.6147),
    "Annaba": (36.9000, 7.7667),
    "Setif": (36.1911, 5.4137),
}


def geocode(address: str) -> tuple[float | None, float | None]:
    url = "https://nominatim.openstreetmap.org/search"
    headers = {"User-Agent": UA}
    params = {"q": address, "format": "jsonv2", "limit": 1}
    try:
        r = requests.get(url, params=params, headers=headers, timeout=30)
        if r.status_code == 429:
            time.sleep(2.0)
            r = requests.get(url, params=params, headers=headers, timeout=30)
        r.raise_for_status()
        data = r.json()
        if not data:
            return None, None
        return float(data[0]["lat"]), float(data[0]["lon"])
    except Exception:
        return None, None


def main() -> None:
    agencies = []
    by_wilaya: dict[str, list[dict[str, Any]]] = {k: [] for k in WILAYA_CAPITAL_COORDS}

    for i, item in enumerate(PILOT_AGENCIES, 1):
        lat, lon = geocode(item["adresse"])
        time.sleep(1.15)
        unsure = []
        if lat is None or lon is None:
            unsure.append("gps")
        agency = {
            "id": f"ag_free_pilot_{i:03d}",
            "wilaya": item["wilaya"],
            "nom": item["nom"],
            "adresse_complete": item["adresse"],
            "telephone": None,
            "site_web": None,
            "email": None,
            "gps": {"latitude": lat, "longitude": lon},
            "nombre_avis_google": None,
            "note_moyenne_google": None,
            "lien_google_maps": None,
            "lien_openstreetmap": None
            if lat is None or lon is None
            else f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}#map=16/{lat}/{lon}",
            "agence_certifiee": None,
            "prix_estime_services_dzd": {
                "constitution_dossier": None,
                "demande_visa": None,
                "recherche_logement": None,
                "assurance_maladie": None,
            },
            "source_name": "Pages Jaunes DZ / PagesMaghreb / Voyage-DZ + Nominatim",
            "source_url": item["source_url"],
            "retrieved_at": time.strftime("%d/%m/%Y"),
            "verification": {
                "is_100_percent_sure": False,
                "unsure_fields": unsure
                + [
                    "telephone",
                    "site_web",
                    "email",
                    "nombre_avis_google",
                    "note_moyenne_google",
                    "agence_certifiee",
                    "prix_estime_services_dzd",
                ],
                "note": "Mode gratuit sans API Google Places; plusieurs champs ne sont pas publiquement exposes.",
            },
        }
        agencies.append(agency)
        by_wilaya[item["wilaya"]].append(agency)

    map_data = []
    for wilaya, (wlat, wlon) in WILAYA_CAPITAL_COORDS.items():
        entries = []
        for a in by_wilaya.get(wilaya, []):
            glat = a["gps"]["latitude"]
            glon = a["gps"]["longitude"]
            entries.append(
                {
                    "nom": a["nom"],
                    "latitude": glat,
                    "longitude": glon,
                    "openstreetmap_url": a["lien_openstreetmap"],
                    "source_url": a["source_url"],
                }
            )
        map_data.append(
            {
                "wilaya": wilaya,
                "latitude": wlat,
                "longitude": wlon,
                "agences": entries,
                "source_name": "OpenStreetMap + annuaires publics",
                "retrieved_at": time.strftime("%d/%m/%Y"),
                "verification": {
                    "is_100_percent_sure": False,
                    "unsure_fields": ["google_rating", "google_reviews_total"],
                    "note": "Coordonnees wilaya = capitale; avis Google indisponibles en mode gratuit.",
                },
            }
        )

    OUT_AGENCIES.write_text(json.dumps(agencies, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MAP.write_text(json.dumps(map_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated: {OUT_AGENCIES}")
    print(f"Generated: {OUT_MAP}")
    print(f"Total agencies: {len(agencies)}")


if __name__ == "__main__":
    main()


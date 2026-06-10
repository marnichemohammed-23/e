from __future__ import annotations

import json
import math
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import requests


ROOT = Path(__file__).resolve().parent
OUT_AGENCIES = ROOT / "agencies_phase2_real.json"
OUT_MAP = ROOT / "map_data_phase2_real.json"

# User-priority list for phase 2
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


@dataclass
class PlaceLite:
    place_id: str
    wilaya: str


def _text_search(api_key: str, query: str) -> list[dict[str, Any]]:
    url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
    params = {"query": query, "key": api_key}
    res = requests.get(url, params=params, timeout=30)
    res.raise_for_status()
    payload = res.json()
    return payload.get("results", [])


def _place_details(api_key: str, place_id: str) -> dict[str, Any]:
    url = "https://maps.googleapis.com/maps/api/place/details/json"
    params = {
        "place_id": place_id,
        "fields": ",".join(
            [
                "name",
                "formatted_address",
                "formatted_phone_number",
                "international_phone_number",
                "website",
                "rating",
                "user_ratings_total",
                "geometry/location",
                "url",
                "place_id",
            ]
        ),
        "key": api_key,
    }
    res = requests.get(url, params=params, timeout=30)
    res.raise_for_status()
    return res.json().get("result", {})


def _score(place: dict[str, Any]) -> float:
    rating = float(place.get("rating") or 0.0)
    reviews = int(place.get("user_ratings_total") or 0)
    return rating * math.log(reviews + 1)


def _extract_candidates(api_key: str) -> list[PlaceLite]:
    candidates: list[PlaceLite] = []
    seen: set[str] = set()

    for wilaya in PRIORITY_WILAYAS:
        queries = [
            f"agence orientation etudes a l etranger {wilaya} Algerie",
            f"cabinet orientation etudes {wilaya} Algerie",
            f"study abroad consultant {wilaya} Algeria",
        ]
        local_ids: set[str] = set()
        for q in queries:
            try:
                results = _text_search(api_key, q)
            except Exception:
                continue
            for r in results:
                pid = r.get("place_id")
                if not pid:
                    continue
                if pid in seen:
                    continue
                local_ids.add(pid)
                seen.add(pid)
            time.sleep(0.25)

        for pid in local_ids:
            candidates.append(PlaceLite(place_id=pid, wilaya=wilaya))

    return candidates


def _agency_from_detail(idx: int, wilaya: str, detail: dict[str, Any]) -> dict[str, Any]:
    loc = (detail.get("geometry") or {}).get("location") or {}
    rating = detail.get("rating")
    reviews = detail.get("user_ratings_total")

    # Heuristic only: no official Algerian "certification" feed is available in this pipeline.
    certifiee_heuristique = bool((rating or 0) >= 4.0 and (reviews or 0) >= 30)

    unsure_fields = []
    if detail.get("website") is None:
        unsure_fields.append("website")
    if detail.get("formatted_phone_number") is None and detail.get("international_phone_number") is None:
        unsure_fields.append("telephone")
    if rating is None:
        unsure_fields.append("note_google")
    if reviews is None:
        unsure_fields.append("nombre_avis_google")

    return {
        "id": f"ag_real_{idx:04d}",
        "wilaya": wilaya,
        "nom": detail.get("name"),
        "adresse_complete": detail.get("formatted_address"),
        "telephone": detail.get("international_phone_number") or detail.get("formatted_phone_number"),
        "site_web": detail.get("website"),
        "email": None,
        "gps": {
            "latitude": loc.get("lat"),
            "longitude": loc.get("lng"),
        },
        "nombre_avis_google": reviews,
        "note_moyenne_google": rating,
        "lien_google_maps": detail.get("url"),
        "agence_certifiee": certifiee_heuristique,
        "certification_note": "Heuristique (rating>=4 et avis>=30), pas une certification officielle.",
        "prix_estime_services_dzd": {
            "constitution_dossier": None,
            "demande_visa": None,
            "recherche_logement": None,
            "assurance_maladie": None,
        },
        "source_name": "Google Places API",
        "source_url": "https://developers.google.com/maps/documentation/places/web-service/overview",
        "retrieved_at": time.strftime("%d/%m/%Y"),
        "verification": {
            "is_100_percent_sure": len(unsure_fields) == 0,
            "unsure_fields": unsure_fields,
            "note": "Email et prix des services ne sont pas exposes de facon fiable via Places API.",
        },
    }


def _map_entry_from_agency(agency: dict[str, Any]) -> dict[str, Any]:
    gps = agency.get("gps") or {}
    return {
        "nom": agency.get("nom"),
        "latitude": gps.get("latitude"),
        "longitude": gps.get("longitude"),
        "google_maps_url": agency.get("lien_google_maps"),
    }


def main() -> None:
    api_key = os.environ.get("GOOGLE_MAPS_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "Missing GOOGLE_MAPS_API_KEY environment variable. "
            "Set it, then rerun: python generate_phase2_agencies_map.py"
        )

    candidates = _extract_candidates(api_key)
    by_wilaya: dict[str, list[dict[str, Any]]] = {w: [] for w in PRIORITY_WILAYAS}

    for c in candidates:
        try:
            detail = _place_details(api_key, c.place_id)
        except Exception:
            continue
        if not detail:
            continue
        by_wilaya[c.wilaya].append(detail)
        time.sleep(0.2)

    final_agencies: list[dict[str, Any]] = []
    idx = 1
    for wilaya in PRIORITY_WILAYAS:
        details = by_wilaya[wilaya]
        details.sort(key=_score, reverse=True)

        # Keep 2-5 if possible
        selected = details[:5]
        if len(selected) < 2:
            selected = details

        for d in selected:
            final_agencies.append(_agency_from_detail(idx, wilaya, d))
            idx += 1

    map_data = []
    for wilaya in PRIORITY_WILAYAS:
        agencies = [a for a in final_agencies if a["wilaya"] == wilaya]
        if not agencies:
            map_data.append(
                {
                    "wilaya": wilaya,
                    "latitude": None,
                    "longitude": None,
                    "agences": [],
                    "verification": {
                        "is_100_percent_sure": False,
                        "unsure_fields": ["wilaya_centroid", "agences"],
                        "note": "Aucune agence retournee par la recherche Places.",
                    },
                }
            )
            continue

        lats = [a["gps"]["latitude"] for a in agencies if a.get("gps", {}).get("latitude") is not None]
        lngs = [a["gps"]["longitude"] for a in agencies if a.get("gps", {}).get("longitude") is not None]
        centroid_lat = round(sum(lats) / len(lats), 6) if lats else None
        centroid_lng = round(sum(lngs) / len(lngs), 6) if lngs else None

        map_data.append(
            {
                "wilaya": wilaya,
                "latitude": centroid_lat,
                "longitude": centroid_lng,
                "agences": [_map_entry_from_agency(a) for a in agencies],
                "source_name": "Google Places API",
                "retrieved_at": time.strftime("%d/%m/%Y"),
                "verification": {
                    "is_100_percent_sure": centroid_lat is not None and centroid_lng is not None,
                    "unsure_fields": [] if centroid_lat is not None else ["wilaya_centroid"],
                    "note": "Le centroid est calcule depuis les agences detectees, pas un centroide administratif officiel.",
                },
            }
        )

    OUT_AGENCIES.write_text(json.dumps(final_agencies, ensure_ascii=False, indent=2), encoding="utf-8")
    OUT_MAP.write_text(json.dumps(map_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Generated: {OUT_AGENCIES}")
    print(f"Generated: {OUT_MAP}")
    print(f"Total agencies: {len(final_agencies)}")


if __name__ == "__main__":
    main()

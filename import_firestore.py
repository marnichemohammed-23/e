from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

import firebase_admin
from firebase_admin import credentials, firestore


ROOT = Path(__file__).resolve().parent
SERVICE_ACCOUNT_PATH = ROOT / "serviceAccountKey.json"

IMPORT_SPECS: list[tuple[str, Path]] = [
    ("scholarships", ROOT / "scholarships.json"),
    ("agencies", ROOT / "agencies.json"),
    ("procedures", ROOT / "procedures.json"),
    ("reviews", ROOT / "reviews.json"),
    ("reports", ROOT / "reports.json"),
    ("agencies", ROOT / "agencies_phase2_free_pilot.json"),
    ("map_data", ROOT / "map_data_phase2_free_pilot.json"),
    ("travel_prices", ROOT / "travel_prices_phase3.json"),
    ("job_opportunities", ROOT / "job_opportunities_phase3.json"),
]


def _parse_date(value: str) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def _normalize_doc(doc: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(doc)
    for field in ("deadline", "dateCreation", "dateVerification"):
        if field in normalized:
            parsed = _parse_date(normalized[field])
            if parsed is not None:
                normalized[field] = parsed
    return normalized


def _load_json_list(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"Missing JSON file: {path}")
    content = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(content, list):
        raise ValueError(f"{path.name} must contain a JSON array")
    return content


def import_collection(db: firestore.Client, collection_name: str, records: list[dict[str, Any]]) -> int:
    writes = 0
    batch = db.batch()
    ops_in_batch = 0

    for idx, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"Invalid record in {collection_name} at index {idx}: expected object")
        doc_id = str(record.get("id") or f"{collection_name}_{idx+1}")
        ref = db.collection(collection_name).document(doc_id)
        batch.set(ref, _normalize_doc(record), merge=True)
        ops_in_batch += 1
        writes += 1

        if ops_in_batch == 450:
            batch.commit()
            batch = db.batch()
            ops_in_batch = 0

    if ops_in_batch > 0:
        batch.commit()

    return writes


def main() -> None:
    if not SERVICE_ACCOUNT_PATH.exists():
        raise FileNotFoundError(
            "serviceAccountKey.json not found in project root. "
            "Download it from Firebase Console > Project settings > Service accounts."
        )

    cred = credentials.Certificate(str(SERVICE_ACCOUNT_PATH))
    firebase_admin.initialize_app(cred)
    db = firestore.client()

    total = 0
    for collection, file_path in IMPORT_SPECS:
        records = _load_json_list(file_path)
        count = import_collection(db, collection, records)
        total += count
        print(f"Imported {count} docs into '{collection}'")

    print(f"Done. Total imported docs: {total}")


if __name__ == "__main__":
    main()

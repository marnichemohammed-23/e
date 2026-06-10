from __future__ import annotations

from pathlib import Path

import firebase_admin
from firebase_admin import credentials, firestore


ROOT = Path(__file__).resolve().parent
SERVICE_ACCOUNT_PATH = ROOT / "serviceAccountKey.json"
COLLECTIONS = [
    "scholarships",
    "agencies",
    "procedures",
    "reviews",
    "reports",
    "map_data",
    "travel_prices",
    "job_opportunities",
]


def main() -> None:
    cred = credentials.Certificate(str(SERVICE_ACCOUNT_PATH))
    firebase_admin.initialize_app(cred)
    db = firestore.client()

    for collection in COLLECTIONS:
        docs = list(db.collection(collection).stream())
        print(f"{collection}: {len(docs)}")


if __name__ == "__main__":
    main()

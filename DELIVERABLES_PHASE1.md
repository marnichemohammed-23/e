# Phase 1 — France / Canada / Germany / Russia

## Final counts (from `scripts/report_dataset_stats.py`)

| Country | Universities | Programs |
|---------|--------------|----------|
| fr      | 43           | 215      |
| ca      | 42           | 210      |
| de      | 42           | 210      |
| ru      | 42           | 210      |
| **Total** | **169**   | **845**  |

- Concept images (study planning, scholarship, visa, language tests): **4**
- Universities with `imageUrl`: **169** (rotating Unsplash pool + attribution in `sourceRefs`)

## Firestore schema (target)

- `countries/{countryCode}` — meta (`countriesMeta` in bundle).
- `countries/{countryCode}/universities/{uniId}` — university fields + **`programs` array** embedded (efficient mobile reads). Subcollection `programs/{id}` can be split later.
- `project_images/{imageId}` — concept images metadata.

Import: `python scripts/import_universities_firestore.py --project YOUR_GCP_PROJECT`  
(Requires `GOOGLE_APPLICATION_CREDENTIALS` and `pip install -r scripts/requirements.txt`.)

## App behavior

- Recommendations use **only** `Phase1Countries.codes` (`fr`, `ca`, `de`, `ru`).
- `CountryCatalogService.loadUniversities()` prefers `assets/seed/phase1_bundle.json`.
- Universities hub: filters (field, degree, tuition), match ranking, pagination, cached images, detail screen `/university-detail`.

## Commands run

```bash
python tools/generate_phase1_seed.py
python scripts/validate_universities_data.py
python scripts/report_dataset_stats.py
```

## Manual steps

1. Confirm programme-level URLs: many `officialProgramUrl` are `null` with note to verify on site (quality rule).
2. Run Firestore import when credentials are ready; optionally replace image URLs with Firebase Storage URLs.
3. Production: replace Unsplash rotation with licensed assets + update `sourceRefs` / `licenseType`.

## Verification checklist

- [ ] Wizard country chips only FR/CA/DE/RU.
- [ ] Results top-3 only among those four.
- [ ] Universities hub: change country, filters, load more, open detail, continue to path focus.
- [ ] Offline: app loads bundle from assets without Firestore.

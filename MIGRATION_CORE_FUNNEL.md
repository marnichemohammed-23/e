# Core funnel migration (product pivot)

## What changed

- **Home**: Default grid shows only **Smart journey**, **Profile**, **Settings**, **About** plus a short subtitle. Non-core modules remain reachable by enabling **Settings → Extra tools (legacy)** (persisted via `FeatureFlags`).
- **Results**: University list removed from the results page; primary next step is **See universities & next steps** → universities hub → path focus → study plan.
- **New routes**: `/journey-universities`, `/path-focus`, `/study-plan` (see `main.dart`).
- **Data**: `RecommendationBundle` now includes `answersSnapshot` for downstream use. `UniversityEntry` supports `officialWebsite`, `pros`/`cons` (localized maps), `lastUpdated`. Seed `assets/seed/universities.json` and new `assets/seed/study_plans.json`.
- **Firestore**: `JourneyProfileService.saveUserPlan` writes `users/{uid}/plans/{id}` and mirrors a local JSON cache key `user_study_plan_json`.

## Modules deactivated in the default UI (not deleted)

- Scholarships, country packs, applications, procedure, calculator, agencies, travel, jobs, map data, report, security dashboard, and related tiles are **hidden** until legacy mode is on. Routes still exist for deep links and gradual removal.

## Seed / admin JSON

- **Universities**: `assets/seed/universities.json` — add fields per `UniversityEntry.fromMap`.
- **Study plans**: `assets/seed/study_plans.json` — structure `plans.default.{visa|scholarship|both}.steps[]` with trilingual `title`, `body`, optional `deadlineHint`, `documents[]`, `officialLinks[]`, `tips`, `pros`, `cons`. Placeholder `{{COUNTRY}}` is replaced at runtime.

## Manual test checklist

1. Fresh install → language → path → complete wizard → results show confidence + **See universities**.
2. Universities hub → change country chips → select uni → **Continue** → path focus (bourse/visa/both) → study plan loads steps.
3. **Save plan** (logged in or guest id) → snackbar; **Share** exports text.
4. **Settings** → toggle legacy → home shows full module grid; toggle off → core grid.
5. Locale AR/FR/EN on new strings (no raw UI strings in new screens).

## Known gaps / placeholders

- Study plan content is **seed-level** and generic; country-specific overrides can be added under `plans.<countryCode>` in `study_plans.json`.
- `CountryCatalogService` still supports a flat Firestore `universities` collection; nested `countries/{cc}/universities` from the spec is not wired yet.
- Agency marketplace and maps are not removed from codebase, only from default navigation.

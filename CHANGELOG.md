# Changelog

## [In Development] - Unreleased

<!--
> [!NOTE]
>

> [!TIP]
>

> [!IMPORTANT]
>

> [!WARNING]
>

> [!CAUTION]
>

Section Order:

### Added
### Fixed
### Changed
### Removed
-->

<!-- Your changes go here -->

### Fixed

- Development dependencies: `minimatch` 11.0.10 → 11.0.31 in the frontend lockfile (Dependabot alert GHSA-p9q2-3w37-w9wr, CPU DoS); the app itself is not affected

## [2.1.2] - 2026-12-27

### Changed

- ESI compatibility date raised to `2026-11-19`
- The development tool `i18next-scanner` uses the i18next version of the app instead of its own i18next 23
- The translation scanner strips TypeScript with Vite; the unmaintained `i18next-scanner-typescript` is removed
- CI: pull requests test the required combinations and Python 3.14 (6 jobs instead of 16); all combinations and Alliance Auth 6 run weekly, by hand and in release pull requests
- Ruff replaces flake8, isort, black, pyupgrade, yesqa, black-disable-checker, pygrep-hooks and the pre-commit hooks `check-ast`, `debug-statements` and `check-builtin-literals`; `.flake8` and `.isort.cfg` move to `.ruff.toml`; pylint runs on all CPU cores (`--jobs=0`)

## [2.1.1] - 2026-12-20

### Fixed

- Dark blue buttons have readable text in the light theme

### Changed

- Frontend: aa-geuthur-react 2.1.0, more contrast for small texts, tables can be sorted with the keyboard

## [2.1.0] - 2026-12-20

### Changed

- Frontend: aa-geuthur-react 2.0.1, the language files are revalidated on every page load, so new translations show up without a hard reload

## [2.0.1] - 2026-12-11

### Changed

- Wider pages on large screens (from 1600px), so the corporation matrix shows more doctrines

## [2.0.0] - 2026-12-09

> [!WARNING]
> Access is only granted by `basic_access`. Users with `corp_access`, `alliance_access`, `manage_access` or `admin_access` but without `basic_access` lose access to the API and the pages; give them `basic_access` as well.

### Added

- The `menu/` endpoint can deliver `badge` and `has_errors` per link (both optional), as defined by the contract of aa-geuthur-react
- Tests: new tox environment `allianceauth-development` (`make tox-tests-development`) and non-blocking CI job "AA Development" against Alliance Auth 6 / Django 6
- Test: the English translation template must not contain `_plural` keys or a plain key next to its `_one`/`_other` forms (Weblate reports them as duplicate strings)

### Fixed

- The setting `AA_CORPTOOLS_DOCTRINE_APP_NAME` now sets the name of the menu entry (default `Doctrine Checker`); before, the menu entry ignored it. The name is no longer translated
- Translation files were still the ones of aa-memberaudit-dc (`madc/…` source references); they are regenerated from `corptools_doctrine`, and the translation files contain all texts of the frontend again
- React Query no longer retries 403, 404 and other 4xx answers three times, so the error shows at once instead of after about seven seconds
- ESI client raising `AttributeError` with `DEBUG=False` because of an empty operations filter; it now uses the public `GetStatus` operation
- `make coverage` exits with the status of the test run instead of 0 when tests fail
- Security (dev only): cross-spawn 7.1.2, minimatch 11, zod 4.6.7, ajv 8.20.0 and vitest 4.1.12
- Log entries show the calling module again (e.g. `corptools_doctrine.tasks`) instead of `corptools_doctrine.providers` for every message: `AppLogger` names each entry after the module it comes from

### Changed

- Requires Alliance Auth 5.5 or newer and Python 3.12 or newer
- The whole API requires `basic_access` centrally (`basic_access_required` around the API URLs); without it every endpoint answers 403
- Permissions are checked only through `General.objects` (`has_basic_access`, `has_corp_access`, …) instead of `user.has_perm` and `is_superuser`; `General.Meta.permissions` stays the single place that defines them, and a test checks every permission string in the code against it
- Every error response of the API has the body `{"error": "<text>"}` (`ErrorSchema`); 400, 403 and 404 answers that used `message` or a plain string change to `error`, status codes and success responses are unchanged
- `User` is imported from `allianceauth.authentication.models` instead of Django
- `General` model gets the `verbose_name` `AA-Corptools-Doctrine-Checker` like the template; only the admin label changes (migration `0005`)
- ESI: compatibility date raised to `2026-08-18`, the OpenAPI spec ships with the package instead of being downloaded at runtime
- Frontend: built on the shared package aa-geuthur-react 2.0.0 (page layout `AuthBase`, `BaseTable`, modals, loaders, menu, i18n init, design tokens) instead of own copies; tables on TanStack Table v9
- Frontend: Manage Doctrines table actions (skills, edit, delete) are an icon `ButtonGroup` with tooltips, like in aa-fenrir
- Frontend: structure, import order and API calls (`Api/calls/…`) follow the app template; i18next 27, react-i18next 18
- Translations: language files other than `en` hold only real translations as Weblate writes them; missing keys fall back to English
- README: new layout with feature table, step-by-step installation, permission and settings tables with current defaults and an update guide
- Code follows the app template: `managers/general.py` (was `general_manager.py`), `AppLogger` from `providers.py`, `helpers/eveonline.py`
- Tests: factories and helpers from `aa-evesde-factory`, `AuthTestCase` instead of `DoctrineCheckerTestCase`
- CI and tooling: checks run only on pull requests and pushes to `master`, Python 3.12 to 3.14 and MySQL 9.7, `release.yml` builds the package on release; Node 26, stylelint 18, pre-commit and `tox.ini` target Python 3.12; Dependabot also checks `/frontend`

### Removed

- Copies of the shared frontend modules now provided by aa-geuthur-react, and the "Showing x-y of n items" line of the table footer
- Unused code: `decorators.py`, the empty `tasks.py` and `templatetags/doctrinechecker.py`, unused loggers
- Outdated test settings `testauth/settings/aa5/`

## [1.0.0] - 2026-01-11

### Added

- React SPA frontend with modernized Alliance Auth BS5 template, TanStack Table, React Query, Lucide icons, and Bootstrap 5 styling
- Dedicated frontend pages: `DoctrinesPage`, `CorporationDoctrinesPage`, `OverviewPage`, and `ManagePage`
- Corporation Doctrines member overview with Badges View (featuring Ready/Not Ready badges and progress indicators) and Matrix View toggle with sticky header and frozen first column
- Progressive chunked background auditing on the frontend with live status spinners, individual row updates, and header audit progress bar
- Interactive modals: `MissingSkillsModal` with clipboard copy helper and `DoctrineSkillsModal` with trained vs. missing skill level indicators
- Composite database indexes on `Doctrine` (`category`, `skilllist`) for covering index execution

### Changed

- Significantly improved doctrine evaluation performance across personal and corporation audits:
  - Bulk-prefetched skills filtered to doctrine-required skills only, eliminating table scans and filesorts
  - Replaced multi-level loops in `SkillListHandler` with direct dictionary mappings
  - Added `DoctrineAuditFilter` (`ninja.FilterSchema`) for efficient query filtering in member audits
- Optimized personal Doctrines page (`DoctrinesPage`) with sectional, on-demand loading per character, local cache persistence, and instant character switching
- Converted tables in `DoctrineSkillsModal` and `MissingSkillsModal` into paginated, searchable `BaseTable` DataTables
- Replaced database & Redis caching (`DoctrineCache`) with optimized bulk database queries and direct indexing
- Modernized backend REST endpoints to typed Ninja schemas with automatic OpenAPI generation

### Fixed

- Fixed Corporation Doctrines skill evaluation bug where user objects were not normalized to integer IDs in bulk queries
- Fixed Corporation Doctrines page displaying logged-in user's corporation name instead of the target corporation name when navigating from Overview or direct URL

### Removed

- Removed legacy Django template views, server-side templates, jQuery scripts, and `DoctrineCache` model

- Removed unused user settings page, components, and endpoints

- Removed obsolete cache hashing helpers (`_build_account_cache_key`, `_get_chars_hash`, `_get_skill_list_hash`) and unused dead methods (`fittings_installed`, `_find_character_skills`, `MissingSkillsSchema`)

- Initial Release

[1.0.0]: https://github.com/Geuthur/aa-corptools-dc/compare/v...v1.0.0 "v1.0.0"
[2.0.0]: https://github.com/Geuthur/aa-corptools-dc/compare/v1.0.0...v2.0.0 "v2.0.0"
[2.0.1]: https://github.com/Geuthur/aa-corptools-dc/compare/v2.0.0...v2.0.1 "v2.0.1"
[2.1.0]: https://github.com/Geuthur/aa-corptools-dc/compare/v2.0.1...v2.1.0 "v2.1.0"
[2.1.1]: https://github.com/Geuthur/aa-corptools-dc/compare/v2.1.0...v2.1.1 "v2.1.1"
[2.1.2]: https://github.com/Geuthur/aa-corptools-dc/compare/v2.1.1...v2.1.2 "v2.1.2"
[in development]: https://github.com/Geuthur/aa-corptools-dc/compare/v2.1.2...HEAD "In Development"

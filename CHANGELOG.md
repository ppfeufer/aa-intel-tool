# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog]
and this project adheres to [Semantic Versioning].

<!--
GitHub MD Syntax:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

Highlighting:
https://docs.github.com/assets/cb-41128/mw-1440/images/help/writing/alerts-rendered.webp

> [!NOTE]
> Highlights information that users should take into account, even when skimming.

> [!TIP]
> Optional information to help a user be more successful.

> [!IMPORTANT]
> Crucial information necessary for users to succeed.

> [!WARNING]
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
> Advised about risks or negative outcomes of certain actions.
-->

## [In Development] - Unreleased

<!--
Section Order:

### Added
### Fixed
### Changed
### Deprecated
### Removed
### Security
### Miscellaneous
-->

<!-- Your changes go here -->

### Changed

- Use AA template tag for Django SRI compatibility

## [4.5.0] - 2026-12-07

### Changed

- Bump `django-eveonline-sde` dependency to >=2.0.0

### Removed

- Support for Python 3.11

## [4.4.0] - 2026-11-03

### Changed

- Use `.pk` instead of `.hash` when referring to the Scan model's primary key

## [4.3.0] - 2026-10-04

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5.5.0 or newer!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version; otherwise, an update to Alliance Auth will be pulled in unsupervised.

### Fixed

- Highlight/Sticky behaviour in Ship Types table on D-Scan result page not working as expected

### Changed

- Switch to `httpx2`
- Translations updated

## [4.2.0] - 2026-08-03

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5.2.0 or newer!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version; otherwise, an update to Alliance Auth will be pulled in unsupervised.

### Changed

- Use `pk` instead of `id` when referring to the primary key of a model instance, since `id` is not guaranteed to be the primary key in Django.
- Migrated to Alliance Auth proxy models for `Permission`, `User` and `Group`
- CSS modernized (If you have an older browser that can't handle the new CSS, update your browser…)
- Translations updated

## [4.1.1] - 2026-07-06

### Added

- Support for Python 3.14

### Changed

- Translations updated

## [4.1.0] - 2026-06-24

### Fixed

- Unexpected argument `corp_id`
- `alliance_name` cannot be NULL

## [4.0.0] - 2026-06-07

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version, otherwise an update to Alliance Auth will be pulled in unsupervised.

### Changed

- Some minor responsiveness improvements to the result tables

### Removed

- Support for Alliance Auth v4

## [3.1.0] - 2026-06-02

### Fixed

- Grammar - No space before ellipsis

### Changed

- Modular providers
- Translations updated

## [3.0.2] - 2026-05-05

### Changed

- Translations updated

### Miscellaneous

- Ready for Alliance Auth v5

## [3.0.1] - 2026-04-07

### Changed

- Translations updated

## [3.0.0] - 2026-02-26

> [!WARNING]
>
> This version includes a dependency change, so please make sure to read the update
> instructions carefully before updating to this version, otherwise, the app will
> not work properly.

### Fixed

- `context["parser_title"]` being set at the wrong time

### Changed

- Replace `eveuniverse` with either SDE or ESI calls

### Update Instructions

After installing this version, modify your `INSTALLED_APPS` in your `local.py` (or
`conf/local.py` for Docker installations):

```python
INSTALLED_APPS = [
    # ...
    "eve_sde",  # Only if not already added for another app
    "aa_intel_tool",  # This one should already be in there
    # ...
]

# This line is right below the `INSTALLED_APPS` list, and only if not already added for another app
INSTALLED_APPS = ["modeltranslation"] + INSTALLED_APPS
```

Add the following new task to ensure the SDE data is kept up to date, if you haven't already added it for another app:

```python
if "eve_sde" in INSTALLED_APPS:
    # Run at 12:00 each day
    CELERYBEAT_SCHEDULE["EVE SDE :: Check for SDE Updates"] = {
        "task": "eve_sde.tasks.check_for_sde_updates",
        "schedule": crontab(minute="0", hour="12"),
    }

    # Set the following when you have a bare metal installation, or Docker with a
    # non-standard storage for `myauth`
    ESDE_TASK_SPLIT = True
```

Migrate and populate SDE:

```shell
python manage.py migrate eve_sde
python manage.py esde_load_sde
```

Migare the app and run static collection:

```shell
python manage.py migrate aa_intel_tool
python manage.py collectstatic --noinput
```

Restart your supervisor after running the commands.

## [2.13.1] - 2026-02-03

### Changed

- Dicts to Enum where applicable
- Translations updated

## [2.13.0] - 2026-01-22

> [!IMPORTANT]
>
> This version is utilising features that are only available in Alliance Auth >= 4.12.0.
> Please make sure to update your Alliance Auth instance before installing this version,
> otherwise, an update to Alliance Auth will be pulled in unsupervised.

### Changed

- Switched to DataTables 2 provided by Alliance Auth, instead of bundling it ourselves
- Minimum requirements:
  - Alliance Auth >= 4.12.0

## [2.12.1] - 2026-01-05

### Changed

- Translations updated

## [2.12.0] - 2025-12-02

### Fixed

- Usage of deprecated DataTables options

### Changed

- Improvements to the result tables
- Translations updated

### Removed

- `allianceauth-app-utils` as dependency

## [2.11.2] - 2025-11-12

### Fixed

- Default sorting of DataTables not working as expected

## [2.11.1] - 2025-11-10

### Fixed

- DataTables 2 Bootstrap styling issues in the new search filters
- Pilot breakdown columns

## [2.11.0] - 2025-11-09

### Changed

- Switched to DataTables 2
- Use Bootstrap class instead of own styling for table width
- Use explicitly translated title as menu item

## [2.10.1] - 2025-11-04

### Fixed

- Django `makemessages` doesn't seem to recognize f-strings anymore

### Changed

- Translations updated

## [2.10.0] - 2025-10-09

### Added

- SVG loading spinner
  - To the scan submission page while the form is being submitted
  - To the scan result page while the DataTables are being initialised

### Changed

- Switched to trusted publishing on PyPI

## [2.9.0] - 2025-09-21

### Fixed

- (JS Error) Uncaught TypeError: Cannot read properties of undefined (reading 'data')

### Changed

- Switch to JS number formatter provided by the Alliance Auth framework
- Minimum requirements
  - Alliance Auth >= 4.10.0

## [2.8.1] - 2025-09-02

### Fixed

- Tooltips and other JS functions not working when using languages other than English

### Changed

- Switch to Terser for JavaScript compression
- JS overhaul/refactor/modernization

## [2.8.0] - 2025-08-14

### Changed

- Use AA framework JS functions
- Minimum requirements
  - Alliance Auth >= 4.9.0

## [2.7.2] - 2025-08-05

### Changed

- Translations updated

## [2.7.1] - 2025-07-08

### Added

- Default/Fallback exception message for `ParserError`

### Changed

- Cast some translated strings to `str` to avoid potential issues
- Translations updated

### Removed

- Unused constants

## [2.7.0] - 2025-06-03

### Changed

- Translations updated

### Removed

- Redundant header from public page
- Cache breaker for static files. Doesn't work as expected with `django-sri`.

## [2.6.3] - 2025-05-05

### Change

- Improve "Unaffiliated / No Alliance" panel in chat list scan, to bring the visual in line with the rest of the panels
- Number of JS events reduced to improve JS performance
- Translations updated

## [2.6.2] - 2025-04-09

### Added

- More tests

### Fixed

- Spelling (It's EVE time, not Eve time)

### Changed

- Python code refactored/optmized
- JavaScript code refactored/optmized
  - HTML markup for the result tables is now unified

## [2.6.1] - 2025-03-07

### Changed

- Improve templatetag code
- Use DataTables native translations instead of our own

## [2.6.0] - 2025-01-31

### Changed

- Use `django-sri` for sri hashes
- Minimum requirements
  - Alliance Auth >= 4.6.0

## [2.5.3] - 2025-01-13

### Added

- Integrity hashes for static CSS and JS files

### Fixed

- Escaping translation strings to fix potential issues with French and Italian translations
- Search field positioning in the DataTables
- Sticky behaviour in fleet composition details tables

### Changed

- Set user agent according to MDN guidelines
- Better JS options merge

## [2.5.2] - 2024-12-14

### Added

- Python 3.13 to the test matrix

### Changed

- Translations updated

## [2.5.1] - 2024-11-01

### Changed

- Ukrainian translation improved

## [2.5.0] - 2024-09-16

### Changed

- Dependencies updated
  - `allianceauth`>=4.3.1
- French translation improved
- German translation improved
- Japanese translation improved
- Lingua codes updated to match Alliance Auth v4.3.1

## [2.4.0] - 2024-07-27

### Added

- Prepared Czech translation for when Alliance Auth supports it

### Changed

- Chinese translation improved
- French translation improved

## [2.3.0] - 2024-06-30

### Added

- Bootstrap tooltips to the scan result tables

### Changed

- French translation updated

## [2.2.0] - 2024-06-23

### Added

- `autofocus` attribute to textarea, so the form field is focused on page load

### Fixed

- "Interesting on grid" section is now properly hidden when no data is available

### Changed

- Refactored `fleetcomp.parser` to reduce complexity and improve readability

### Removed

- Support for Python 3.8 and Python 3.9

## [2.1.1] - 2024-05-16

### Changed

- Translations updated

## [2.1.0] - 2024-04-21

### Added

- Total mass to ship class tables

### Fixed

- zKillboard Link for corporations in scan results (Fixing #81)
- Ship with cosmic sig-like name makes parsing fail (Fixing #82)

## [2.0.0] - 2024-03-16

> [!NOTE]
>
> **This version needs at least Alliance Auth v4.0.0!**
>
> Please make sure to update your Alliance Auth instance **before**
> you install this version, otherwise, an update to Alliance Auth will
> be pulled in unsupervised.

### Added

- Compatibility to Alliance Auth v4
  - Bootstrap 5
  - Django 4.2

### Changed

- JS modernized
- CSS modernizes
- Templates changed to Bootstrap 5
- Translations improved

### Removed

- Compatibility to Alliance Auth v3

## [2.0.0-beta.1] - 2024-02-18

> [!NOTE]
>
> **This version needs at least Alliance Auth v4.0.0b1!**
>
> Please make sure to update your Alliance Auth instance **before**
> you install this version, otherwise, an update to Alliance Auth will
> be pulled in unsupervised.

### Added

- Compatibility to Alliance Auth v4
  - Bootstrap 5
  - Django 4.2

### Changed

- JS modernized
- CSS modernizes
- Templates changed to Bootstrap 5
- Translations improved

### Removed

- Compatibility to Alliance Auth v3

## [1.2.0] - 2023-10-04

> [!NOTE]
>
> **This is the last version compatible with Alliance Auth v3.**

### Added

- Support for lazy loading images, which should speed up the page load on larger scans

### Changed

- JS modernized
- Translations improved
  - Korean
  - Russian
  - Spanish

## [1.1.3] - 2023-09-26

### Fixed

- Capitalization for translatable strings

### Changed

- Translations updated

### Removed

- Unused Python file

## [1.1.2] - 2023-09-14

### Fixed

- Wrongfully triggered sticky highlight when clicking on a link in a result table row

### Change

- Use `bulk_create` on save action to create the scan data sections instead of saving
  each section individually
- JS compressed

## [1.1.1] - 2023-09-02

### Changed

- Korean translation improved

## [1.1.0] - 2023-09-01

### Added

- Korean translation

## [1.0.1] - 2023-08-31

This version is purely to push changes in the README to Pypi.

### Fixed

- Some little whoopsies in README

## [1.0.0] - 2023-08-31

**First Public Release**

### Added

- MySQL script to drop the DB tables

### Fixed

- Pilots in fleet count on fleet composition result page
- Missing semicolons in JavaScripts
- JS function attribute name
- Translations cleaned up

### Changed

- Migrations from Alpha-versions reset

### Update Instructions for Updating From an Alpha-Version

> **Note**
>
> If you have installed one of the Alpa-Versions before, make sure to follow these
> instructions **before** you update to this version. If you install this app for the
> very first time, feel free to happily ignore this section.

#### Remove the Migrations and DB Tables

During the alpha phase a number of DB migrations accumulated, which is, for obvious
reasons, not ideal for the first public version to have. So, they need to be reset.
This will happen in 2 steps.

##### From Django

Run the following command in your virtual environment:

```shell
python manage.py migrate aa_intel_tool zero --fake
```

This will remove the migration information from Django.

##### From Your MySQL Database

Now you need to remove the DB tables. This needs to be done to make sure the new
migration runs without issues. Don't worry, this is not hard at all, I've prepared a
little something for you.

All you need to do is, log in to your MySQL server from your console. and select the
Alliance Auth DB.

Log in:

```shell
mysql -h localhost -u allianceserver -p
```

Switch to the `alliance_auth` DB:

```mysql
USE alliance_auth;
```

Now copy/paste the following:

```mysql
SET FOREIGN_KEY_CHECKS=0;
DROP TABLE IF EXISTS aa_intel_tool_scandata;
DROP TABLE IF EXISTS aa_intel_tool_scan;
SET FOREIGN_KEY_CHECKS=1;
```

Once done, exit out of your MySQL server and run the update as usual.

## [0.0.1-alpha.14] - 2023-08-28

Hopefully the last one before official release…

### Added

- Fleet composition scan as intel type

### Changed

- Moved template designation to `SUPPORTED_INTEL_TYPES` constant
- Translation files updated

## [0.0.1-alpha.13] - 2023-08-25

### Added

- `fetchAjaxData` function introduced to our JS framework

## [0.0.1-alpha.12] - 2023-08-24

### Added

- Upwell structures on grid to D-Scan result page
- Deployables on grid to D-Scan result page
- Pos / Pos Modules on grid to D-Scan result page
- Destination system to Ansiblex Jump Gate in D-Scan

### Changed

- Chat list parser re-enabled. See Warning in [README.md](https://github.com/ppfeufer/aa-intel-tool/blob/master/README.md#settings) (=> Settings).

## [0.0.1-alpha.11] - 2023-08-23

### Changed

- Sticky highlight in D-Scan tables re-introduced
- "On grid" detection for Upwell structures improved
- Only show a D-Scan table when there is actual data available

## [0.0.1-alpha.10] - 2023-08-22

### Added

- Unique relation between scan and scan section in the database table
- Detection of Upwell structures that are on grid on D-Scans (No UI for it yet, though)

### Fixed

- Return empty jSon when no data for ajax call
- Empty scan sections will no longer be stored in the database

### Removed

- Nonsensical exclude clause

## [0.0.1-alpha.9] - 2023-08-22

### Changed

- On grid detection for D-Scans improved
- Ship parser refactored
- JS for highlighting in D-Scan result tables improved
- Sticky highlight in D-Scan tables removed for the time being for being faulty

## [0.0.1-alpha.8] - 2023-08-15

### Changed

- Hard disabling the chat list parser for now

## [0.0.1-alpha.7] - 2023-08-13

### Fixed

- Bootstrap CSS fix (Sounds weird, but it is what it is…)
- Make D-Scan regex less greedy

### Changed

- Order admin list by creation date descending
- Reduced the size of the saved jSon data

## [0.0.1-alpha.6] - 2023-08-12

### Changed

- Django admin page finished
- Modal verbose names
- Admin descriptions are now translatable

## [0.0.1-alpha.5] - 2023-08-12

### Fixed

- Dealing with re-used character names from biomassed characters years ago

### Changed

- Use the `EveCharacter` model functions to generate character portraits and alliance-
  and corp logos

## [0.0.1-alpha.4] - 2023-08-11

### Changed

- Moved regex patterns to their own dedicated constant `REGEX_PATTERN`
- Clearer error messages
- Constant `SUPPORTED_INTEL_TYPES` extended
- pre-commit config cleaned up
- Pre-load command renamed

## [0.0.1-alpha.3] - 2023-08-11

### Changed

- Raise exceptions instead of returning `None` for our parser
- Deactivate no yet implemented module (fleet composition) by default

## [0.0.1-alpha.2] - 2023-08-10

### Added

- Command to pre-load Eve data

## [0.0.1-alpha.1] - 2023-08-10

### Added

- Chat Scan Module
- D-Scan Module

<!-- Links -->

[0.0.1-alpha.1]: https://github.com/ppfeufer/aa-intel-tool/commits/v0.0.1-alpha.1 "v0.0.1-alpha.1"
[0.0.1-alpha.10]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.9...v0.0.1-alpha.10 "v0.0.1-alpha.10"
[0.0.1-alpha.11]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.10...v0.0.1-alpha.11 "v0.0.1-alpha.11"
[0.0.1-alpha.12]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.11...v0.0.1-alpha.12 "v0.0.1-alpha.12"
[0.0.1-alpha.13]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.12...v0.0.1-alpha.13 "v0.0.1-alpha.13"
[0.0.1-alpha.14]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.13...v0.0.1-alpha.14 "v0.0.1-alpha.14"
[0.0.1-alpha.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.1...v0.0.1-alpha.2 "v0.0.1-alpha.2"
[0.0.1-alpha.3]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.2...v0.0.1-alpha.3 "v0.0.1-alpha.3"
[0.0.1-alpha.4]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.3...v0.0.1-alpha.4 "v0.0.1-alpha.4"
[0.0.1-alpha.5]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.4...v0.0.1-alpha.5 "v0.0.1-alpha.5"
[0.0.1-alpha.6]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.5...v0.0.1-alpha.6 "v0.0.1-alpha.6"
[0.0.1-alpha.7]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.6...v0.0.1-alpha.7 "v0.0.1-alpha.7"
[0.0.1-alpha.8]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.7...v0.0.1-alpha.8 "v0.0.1-alpha.8"
[0.0.1-alpha.9]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.9...v0.0.1-alpha.9 "v0.0.1-alpha.9"
[1.0.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v0.0.1-alpha.14...v1.0.0 "v1.0.0"
[1.0.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.0.0...v1.0.1 "v1.0.1"
[1.1.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.0.1...v1.1.0 "v1.1.0"
[1.1.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.1.0...v1.1.1 "v1.1.1"
[1.1.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.1.1...v1.1.2 "v1.1.2"
[1.1.3]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.1.2...v1.1.3 "v1.1.3"
[1.2.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.1.3...v1.2.0 "v1.2.0"
[2.0.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.2.0...v2.0.0 "v2.0.0"
[2.0.0-beta.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v1.2.0...v2.0.0-beta.1 "v2.0.0-beta.1"
[2.1.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.0.0...v2.1.0 "v2.1.0"
[2.1.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.1.0...v2.1.1 "v2.1.1"
[2.10.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.9.0...v2.10.0 "v2.10.0"
[2.10.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.10.0...v2.10.1 "v2.10.1"
[2.11.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.10.1...v2.11.0 "v2.11.0"
[2.11.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.11.0...v2.11.1 "v2.11.1"
[2.11.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.11.1...v2.11.2 "v2.11.2"
[2.12.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.11.2...v2.12.0 "v2.12.0"
[2.12.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.12.0...v2.12.1 "v2.12.1"
[2.13.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.12.1...v2.13.0 "v2.13.0"
[2.13.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.13.0...v2.13.1 "v2.13.1"
[2.2.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.1.1...v2.2.0 "v2.2.0"
[2.3.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.2.0...v2.3.0 "v2.3.0"
[2.4.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.3.0...v2.4.0 "v2.4.0"
[2.5.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.4.0...v2.5.0 "v2.5.0"
[2.5.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.5.0...v2.5.1 "v2.5.1"
[2.5.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.5.1...v2.5.2 "v2.5.2"
[2.5.3]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.5.2...v2.5.3 "v2.5.3"
[2.6.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.5.3...v2.6.0 "v2.6.0"
[2.6.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.6.0...v2.6.1 "v2.6.1"
[2.6.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.6.1...v2.6.2 "v2.6.2"
[2.6.3]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.6.2...v2.6.3 "v2.6.3"
[2.7.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.6.3...v2.7.0 "v2.7.0"
[2.7.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.7.0...v2.7.1 "v2.7.1"
[2.7.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.7.1...v2.7.2 "v2.7.2"
[2.8.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.7.2...v2.8.0 "v2.8.0"
[2.8.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.8.0...v2.8.1 "v2.8.1"
[2.9.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.8.1...v2.9.0 "v2.9.0"
[3.0.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v2.13.1...v3.0.0 "v3.0.0"
[3.0.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v3.0.0...v3.0.1 "v3.0.1"
[3.0.2]: https://github.com/ppfeufer/aa-intel-tool/compare/v3.0.1...v3.0.2 "v3.0.2"
[3.1.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v3.0.2...v3.1.0 "v3.1.0"
[4.0.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v3.1.0...v4.0.0 "v4.0.0"
[4.1.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.0.0...v4.1.0 "v4.1.0"
[4.1.1]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.1.0...v4.1.1 "v4.1.1"
[4.2.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.1.1...v4.2.0 "v4.2.0"
[4.3.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.2.0...v4.3.0 "v4.3.0"
[4.4.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.3.0...v4.4.0 "v4.4.0"
[4.5.0]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.4.0...v4.5.0 "v4.5.0"
[in development]: https://github.com/ppfeufer/aa-intel-tool/compare/v4.5.0...HEAD "In Development"
[keep a changelog]: http://keepachangelog.com/ "Keep a Changelog"
[semantic versioning]: http://semver.org/ "Semantic Versioning"

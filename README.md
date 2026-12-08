<div align="center">

# 📚 AA Corp Tools Doctrine Checker

**Doctrine Checker addon for [Corp Tools](https://pypi.org/project/allianceauth-corptools/) on [Alliance Auth](https://gitlab.com/allianceauth/allianceauth).**
See which of your characters are ready for which doctrine, and which skills are still missing.

[![Release](https://img.shields.io/pypi/v/aa-corptools-dc?label=release)](https://pypi.org/project/aa-corptools-dc/)
[![Python](https://img.shields.io/pypi/pyversions/aa-corptools-dc)](https://pypi.org/project/aa-corptools-dc/)
[![Django](https://img.shields.io/pypi/frameworkversions/django/aa-corptools-dc.svg?label=django)](https://pypi.org/project/aa-corptools-dc/)
[![License](https://img.shields.io/github/license/geuthur/aa-corptools-dc)](LICENSE)
<br>
[![Checks](https://github.com/Geuthur/aa-corptools-dc/actions/workflows/autotester.yml/badge.svg)](https://github.com/Geuthur/aa-corptools-dc/actions/workflows/autotester.yml)
[![codecov](https://codecov.io/gh/Geuthur/aa-corptools-dc/graph/badge.svg?token=YfJSsDECUm)](https://codecov.io/gh/Geuthur/aa-corptools-dc)
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/Geuthur/aa-corptools-dc/master.svg)](https://results.pre-commit.ci/latest/github/Geuthur/aa-corptools-dc/master)
[![Translation status](https://weblate.geuthur.de/widget/allianceauth/aa-corptools-doctrine-checker/svg-badge.svg)](https://weblate.geuthur.de/engage/allianceauth/)

[Features](#-features) · [Screenshots](#-screenshots) · [Installation](#-installation) · [Permissions](#-permissions) · [Settings](#%EF%B8%8F-settings) · [Updating](#-updating) · [Translations](#-translations)

</div>

______________________________________________________________________

## ✨ Features

|     | Area                      | What you get                                                                                                                                                     |
| :-: | :------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 👤  | **Doctrines**             | Doctrines grouped by category, showing per character whether the required skills are trained, with a character selector for alts and the list of required skills |
| ❌  | **Missing skills**        | For every doctrine a list of the missing skills with trained and needed level, and a button that copies them as a skill plan to the clipboard                    |
| 🏢  | **Corporation Doctrines** | Readiness of all members of a corporation, as badges or as a matrix, with search by character or alt name and a category filter                                  |
| 🗂️  | **Overview**              | Account overview and corporation overview of everything you may see, with a link to the doctrines of each entry                                                  |
| 🛠️  | **Manage**                | Add, edit and delete doctrines by pasting a skill plan, with category, order weight and a switch to show or hide a doctrine on the audit                         |

**Everywhere**

- 🔐 Every page and every API endpoint requires `basic_access`; what a user sees beyond their own characters depends on the [permissions](#-permissions)
- 🌍 Translated into several languages via Weblate

## 📸 Screenshots

<table>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-corptools-dc/master/corptools_doctrine/images/characters.png" alt="Characters" width="400"><br><b>Characters</b></td>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-corptools-dc/master/corptools_doctrine/images/missing.png" alt="Missing Skills" width="400"><br><b>Missing Skills</b></td>
  </tr>
  <tr>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-corptools-dc/master/corptools_doctrine/images/doctrine.png" alt="Doctrine" width="400"><br><b>Doctrine</b></td>
    <td align="center"><img src="https://raw.githubusercontent.com/geuthur/aa-corptools-dc/master/corptools_doctrine/images/admin.png" alt="Administration" width="400"><br><b>Administration</b></td>
  </tr>
</table>

## 📦 Installation

> [!IMPORTANT]
> **Requirements:** Alliance Auth **5.5** or newer, Python 3.12 to 3.14 and [Corp Tools](https://pypi.org/project/allianceauth-corptools/) 2.15.2 or newer; it is installed automatically with the package.
> The skills of the characters come from Corp Tools, so Corp Tools has to be set up and updating the characters of your members.

### 1. Install the package

Activate the virtual environment of your Alliance Auth, then:

```shell
pip install aa-corptools-dc
```

### 2. Add the apps to `local.py`

```python
INSTALLED_APPS += [
    "corptools",  # skip if already installed
    "corptools_doctrine",
]
```

The app has no scheduled tasks of its own.

### 3. Migrate and collect static files

```shell
python manage.py migrate corptools_doctrine
python manage.py collectstatic --noinput
```

### 4. Restart Alliance Auth

Restart your supervisor services (or containers) so the new app is loaded.

### 5. Give permissions and add doctrines

Give your members `corptools_doctrine.basic_access` (see [Permissions](#-permissions)). Users with `manage_access` then add the doctrines under **Doctrine Checker → Manage**.

<details>
<summary><b>Optional: own log file</b></summary>

Make sure Alliance Auth can write to the `log` folder.

```python
LOGGING["handlers"]["ct_doctrine_checker_file"] = {
    "level": "INFO",
    "class": "logging.handlers.RotatingFileHandler",
    "filename": os.path.join(BASE_DIR, "log/corptools_doctrine.log"),
    "formatter": "verbose",
    "maxBytes": 1024 * 1024 * 5,
    "backupCount": 5,
}
LOGGING["loggers"]["extensions.corptools_doctrine"] = {
    "handlers": ["ct_doctrine_checker_file", "console", "extension_file"],
    "level": "DEBUG",
}
```

</details>

## 🔐 Permissions

> [!WARNING]
> `basic_access` is required for everything. Users with one of the other permissions but without `basic_access` get no access to the pages and the API.

| Permission        | Who should get it      | Grants                                                                            |
| :---------------- | :--------------------- | :-------------------------------------------------------------------------------- |
| `basic_access`    | All members            | Use the app and see the doctrines and the missing skills of their own characters  |
| `corp_access`     | Corporation leadership | Menu entry **Corporation Doctrines**; see the characters of their own corporation |
| `alliance_access` | Alliance leadership    | See the characters of their own alliance                                          |
| `manage_access`   | Doctrine managers      | Menu entry **Manage**: create, edit and delete doctrines                          |
| `admin_access`    | Admins                 | See all characters and corporations; menu entry **Manage** and managing doctrines |

## ⚙️ Settings

All settings are optional and go into `local.py`.

| Setting                          | Default              | Description                 |
| :------------------------------- | :------------------- | :-------------------------- |
| `AA_CORPTOOLS_DOCTRINE_APP_NAME` | `"Doctrine Checker"` | Name of the app in the menu |

## 🔄 Updating

```shell
pip install -U aa-corptools-dc
python manage.py migrate corptools_doctrine
python manage.py collectstatic --noinput
```

Then restart Alliance Auth. Check the [CHANGELOG](CHANGELOG.md) for breaking changes first.

## 🌍 Translations

[![Translations](https://weblate.geuthur.de/widget/allianceauth/aa-corptools-doctrine-checker/multi-auto.svg)](https://weblate.geuthur.de/engage/allianceauth/)

Help translate AA Corp Tools Doctrine Checker into your language on [Weblate](https://weblate.geuthur.de/engage/allianceauth/).

## 🤝 Contributing

Bug reports and ideas are welcome in the [issues](https://github.com/Geuthur/aa-corptools-dc/issues). Before a pull request, please read the [contribution guidelines](CONTRIBUTING.md).

If you like the app, you can support it here:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/W7W810Q5J4)

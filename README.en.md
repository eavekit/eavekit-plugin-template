<img src="docs/banner.svg" width="100%" alt="Plugin template: new plugins start here">

# Plugin template

[简体中文](README.md) | English

[![Tests](https://img.shields.io/github/actions/workflow/status/eavekit/eavekit-plugin-template/check.yml?event=pull_request&label=Tests)](https://github.com/eavekit/eavekit-plugin-template/actions/workflows/check.yml)
[![Framework](https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-template%2Fmain%2Fpyproject.toml&search=eavekit%3E%3D%28%5B0-9.%5D%2B%29&replace=%E2%89%A5%20$1&label=Framework&color=blue)](https://github.com/eavekit/eavekit/releases)
[![Python](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-template%2Fmain%2Fpyproject.toml&label=Python)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/eavekit/eavekit-plugin-template?label=License)](LICENSE)

A starting point for EaveKit (屋檐) plugins, with the smallest working version of a table, routes, permissions, settings, a scheduled task, tests and the release process.

## How to use it

1. Click **Use this template** in the top right to create a repository. Call it `eavekit-plugin-name`, add the topic `eavekit-plugin`, and clone it.
2. Put in your own name. The short name can contain only lowercase letters, digits and underscores, and can't be changed after you publish. The second argument is the Chinese name:

   ```bash
   python rename.py drinks 茶水间
   ```

3. Install and run the tests:

   ```bash
   pip install vendor/*.whl
   pip install --find-links vendor -e '.[dev]'
   pytest && (cd web && node --test)
   ```

Then go on with [Write a plugin](https://github.com/eavekit/eavekit/blob/main/docs/en/write-a-plugin.md).

## Folders

```text
README.md           introduction and instructions, in Chinese
README.en.md        the same in English. Delete it if you don't want it, along with the link in README.md
CHANGELOG.md        changelog, used as the release notes
pyproject.toml      name, version, dependencies
eavekit_example/    back end. The icon, icon.svg, goes here too
  locales/          text of the back end, zh-CN.json and en.json
web/                front end
  locales/          text of the front end, also in two files
tests/              tests. Build on these. The framework provides the test site
docs/               banner, and long texts that don't fit in the README
vendor/             the framework's packages
.github/workflows/  refers to the shared checks
```

## Languages

Text on the page isn't written in the code. It's in `locales/zh-CN.json` and `locales/en.json`, and the code has only keys. The format is ICU MessageFormat:

| Where | How |
|---|---|
| Back end | `T("list.full", most=100)`, with `T` in `eavekit_example/text.py` |
| Front end | `t('list.count', { n: 3 })`, with `t` from `web/text.js` |

`pytest` checks that both languages have the same keys and parameters, that every key used in the code exists, and that no Chinese text was left in the code. If some Chinese shouldn't be translated, give the reason at the end of the line, for example `# i18n: value stored in the database`. For the rules, see [section 3 of the protocol](https://github.com/eavekit/eavekit/blob/main/protocol/en/plugin.md#languages-trial).

After you run `rename.py`, the English name comes from the short name. Change it to a suitable one in both `en.json` files and in `README.en.md`.

Below is a finished plugin README. After you run `rename.py`, it becomes the new plugin's `README.en.md`. For how to write one, see [Plugin READMEs](https://github.com/eavekit/eavekit/blob/main/docs/plugin-readme.md) (Chinese). The repository addresses in the badges are replaced too. The badge service can't read private repositories. For those, see [badges](https://github.com/eavekit/eavekit/blob/main/docs/plugin-readme.md#徽标) (Chinese).

## License

[Apache-2.0](LICENSE)

Plugins made from this template belong to whoever makes them, and you can choose your own license: replace or delete both `LICENSE` files, then change `license` in `pyproject.toml` and `web/package.json`, and the license section in the READMEs.

<!-- The new plugin's README starts here -->

# Example

[简体中文](README.md) | English

[![Version](https://img.shields.io/github/v/release/eavekit/eavekit-plugin-example?label=Version)](https://github.com/eavekit/eavekit-plugin-example/releases/latest)
[![Tests](https://img.shields.io/github/actions/workflow/status/eavekit/eavekit-plugin-example/check.yml?event=pull_request&label=Tests)](https://github.com/eavekit/eavekit-plugin-example/actions/workflows/check.yml)
[![Framework](https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-example%2Fmain%2Fpyproject.toml&search=eavekit%3E%3D%28%5B0-9.%5D%2B%29&replace=%E2%89%A5%20$1&label=Framework&color=blue)](https://github.com/eavekit/eavekit/releases)
[![Python](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-example%2Fmain%2Fpyproject.toml&label=Python)](https://www.python.org/downloads/)
[![License](https://img.shields.io/github/license/eavekit/eavekit-plugin-example?label=License)](LICENSE)

Write short entries. A pattern for new plugins.

## What it does

- Add and view short entries.
- Tells you when the limit is reached, and never drops anything.
- Empty entries are cleaned up every hour.
- Available in Simplified Chinese and English.

It doesn't support categories, attachments or sharing.

## Install and turn on

Requires protocol 0.1 and framework 0.1.32. Supports SQLite, PostgreSQL, MySQL and MariaDB. Creating the plugin takes no arguments.

```bash
pip install vendor/*.whl
```

```python
kit = Kit(Site(), [Example()])
```

To stop using it, remove the plugin from the list and restart.

## Dependencies

None.

## Settings

| Key | Name | Default | Description |
|---|---|---|---|
| `example_max` | Maximum entries | 100 | You can't add more after reaching this limit. 0 to 10,000 |

## Permissions

| Key | What it allows | Suggested for |
|---|---|---|
| `example:edit` | Add entries | Regular members |

## API

| Route | Who can call it | What it does |
|---|---|---|
| `GET /example` | Anyone signed in | Lists entries |
| `POST /example` | `example:edit` | Adds an entry. Put the content in `text` in the request body, up to 200 characters. Returns 409 when the limit is reached |

## Tables

| Table | What it stores | Personal data |
|---|---|---|
| `example_items` | Content and author | Yes, people write the content themselves |

Empty entries are cleaned up every hour.

## Disable and remove

The table is kept after you disable the plugin, and works as before when you install it again. If you no longer need it, back up first, then drop the `example_items` table.

## Upgrade notes

For what changed in each version, how to upgrade and whether you can roll back, see [CHANGELOG.md](CHANGELOG.md) (Chinese).

## Development

```bash
pip install vendor/*.whl
pip install --find-links vendor -e '.[dev]'
pytest && (cd web && node --test)
```

Testing on PostgreSQL or MySQL wipes the target database, so point it only at an empty one kept for testing:

```bash
EAVEKIT_TEST_DB=postgresql+psycopg://user:password@127.0.0.1/empty pytest
EAVEKIT_TEST_DB="mysql+pymysql://user:password@127.0.0.1/empty?charset=utf8mb4" pytest
```

[Testing](https://github.com/eavekit/eavekit/blob/main/docs/en/test-a-plugin.md) · [Releasing](https://github.com/eavekit/eavekit/blob/main/docs/release.md) (Chinese)

## License

[Apache-2.0](LICENSE)

<img src="docs/banner.svg" width="100%" alt="插件模板：新插件，从这里搬进来">

# 插件模板

简体中文 | [English](README.en.md)

[![测试](https://img.shields.io/github/actions/workflow/status/eavekit/eavekit-plugin-template/check.yml?event=pull_request&label=%E6%B5%8B%E8%AF%95)](https://github.com/eavekit/eavekit-plugin-template/actions/workflows/check.yml)
[![框架](https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-template%2Fmain%2Fpyproject.toml&search=eavekit%3E%3D%28%5B0-9.%5D%2B%29&replace=%E2%89%A5%20$1&label=%E6%A1%86%E6%9E%B6&color=blue)](https://github.com/eavekit/eavekit/releases)
[![Python](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-template%2Fmain%2Fpyproject.toml&label=Python)](https://www.python.org/downloads/)
[![许可证](https://img.shields.io/github/license/eavekit/eavekit-plugin-template?label=%E8%AE%B8%E5%8F%AF%E8%AF%81)](LICENSE)

屋檐插件的起始模板，包含数据表、接口、权限、设置、定时任务、测试和发版流程的最小写法。

## 使用方法

1. 点击右上角的 **Use this template** 创建仓库，名称为 `eavekit-plugin-短名`，添加主题标签 `eavekit-plugin`，然后克隆到本地。
2. 替换为自己的名称。短名只能使用小写字母、数字和下划线，发布后不能修改：

   ```bash
   python rename.py drinks 茶水间
   ```

3. 安装并运行测试：

   ```bash
   pip install vendor/*.whl
   pip install --find-links vendor -e '.[dev]'
   pytest && (cd web && node --test)
   ```

完成后按照[编写插件](https://github.com/eavekit/eavekit/blob/main/docs/write-a-plugin.md)继续开发。

## 目录结构

```text
README.md           介绍和说明
README.en.md        英文说明。不需要时删除，并删去 README.md 中的链接
CHANGELOG.md        更新日志，发版时作为发布说明
pyproject.toml      名称、版本、依赖
eavekit_example/    后端，图标 icon.svg 也放在这里
  locales/          后端的文字，zh-CN.json 和 en.json
web/                前端
  locales/          前端的文字，同样两份
tests/              测试，在此基础上修改，测试用的站点由框架提供
docs/               头图和不适合放进 README 的长文
vendor/             框架的安装包
.github/workflows/  引用公用的检查
```

## 多语言

界面文字不写在代码里，放在 `locales/zh-CN.json` 和 `locales/en.json`，代码只写键，格式为 ICU MessageFormat：

| 位置 | 写法 |
|---|---|
| 后端 | `T("list.full", most=100)`，`T` 在 `eavekit_example/text.py` |
| 前端 | `t('list.count', { n: 3 })`，`t` 由 `web/text.js` 提供 |

`pytest` 会检查两种语言的键和参数是否一致、代码用到的键是否都有、是否有遗漏的中文。不需要翻译的中文，在行末注明原因，例如 `# i18n: 存进数据库的值`。规则见[协议第 3 节](https://github.com/eavekit/eavekit/blob/main/protocol/plugin.md#多语言试用)。

运行 `rename.py` 后，英文名默认由短名转换而来，在两份 `en.json` 和 `README.en.md` 中改为合适的名称。

下方是一份写好的插件说明，运行 `rename.py` 后成为新插件的 `README.md`，写法见[插件说明的写法](https://github.com/eavekit/eavekit/blob/main/docs/plugin-readme.md)。徽标中的仓库地址会一并替换。徽标服务无法读取私有仓库，私有仓库的写法见[徽标](https://github.com/eavekit/eavekit/blob/main/docs/plugin-readme.md#徽标)。

## 许可证

[Apache-2.0](LICENSE)

使用模板创建的插件归创建者所有，可以自行选择许可证：替换或删除两份 `LICENSE`，再修改 `pyproject.toml` 和 `web/package.json` 中的 `license`，以及 README 中的许可证一节。

<!-- 新插件的说明从这里开始 -->

# 示例

简体中文 | [English](README.en.md)

[![版本](https://img.shields.io/github/v/release/eavekit/eavekit-plugin-example?label=%E7%89%88%E6%9C%AC)](https://github.com/eavekit/eavekit-plugin-example/releases/latest)
[![测试](https://img.shields.io/github/actions/workflow/status/eavekit/eavekit-plugin-example/check.yml?event=pull_request&label=%E6%B5%8B%E8%AF%95)](https://github.com/eavekit/eavekit-plugin-example/actions/workflows/check.yml)
[![框架](https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-example%2Fmain%2Fpyproject.toml&search=eavekit%3E%3D%28%5B0-9.%5D%2B%29&replace=%E2%89%A5%20$1&label=%E6%A1%86%E6%9E%B6&color=blue)](https://github.com/eavekit/eavekit/releases)
[![Python](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Feavekit%2Feavekit-plugin-example%2Fmain%2Fpyproject.toml&label=Python)](https://www.python.org/downloads/)
[![许可证](https://img.shields.io/github/license/eavekit/eavekit-plugin-example?label=%E8%AE%B8%E5%8F%AF%E8%AF%81)](LICENSE)

记录简短条目，供新插件参考。

## 做什么

- 添加和查看简短条目。
- 达到数量上限时提示，不会丢弃内容。
- 每小时自动清理空条目。
- 界面支持简体中文和英文。

不支持：分类、附件、分享。

## 安装和开关

需要协议 0.1、框架 0.1.32，支持 SQLite、PostgreSQL、MySQL 和 MariaDB，创建插件时无需参数。

```bash
pip install vendor/*.whl
```

```python
kit = Kit(Site(), [Example()])
```

停用：从清单中移除插件，然后重启。

## 依赖

没有。

## 设置

| 键 | 名称 | 默认 | 说明 |
|---|---|---|---|
| `example_max` | 最大条数 | 100 | 达到后不能再添加，0 到 10000 |

## 权限

| 键 | 能做什么 | 建议给谁 |
|---|---|---|
| `example:edit` | 添加示例 | 普通成员 |

## 接口

| 接口 | 谁能调 | 做什么 |
|---|---|---|
| `GET /example` | 登录 | 列出条目 |
| `POST /example` | `example:edit` | 添加条目，内容放在请求体的 `text` 中，最多 200 字。达到数量上限时返回 409 |

## 数据表

| 表 | 存什么 | 有没有个人信息 |
|---|---|---|
| `example_items` | 内容和作者 | 有，内容由用户填写 |

每小时清理空条目。

## 停用和移除

停用后数据表保留，重新安装后照常使用。不再使用时，先备份，再删除 `example_items` 表。

## 升级记录

### 0.1.0

各版本的更新内容、升级方法和能否回退，见 [CHANGELOG.md](CHANGELOG.md)。

## 开发

```bash
pip install vendor/*.whl
pip install --find-links vendor -e '.[dev]'
pytest && (cd web && node --test)
```

使用 PostgreSQL 或 MySQL 测试时，会清空目标数据库，只能指向专用的空库：

```bash
EAVEKIT_TEST_DB=postgresql+psycopg://用户:密码@127.0.0.1/空库 pytest
EAVEKIT_TEST_DB="mysql+pymysql://用户:密码@127.0.0.1/空库?charset=utf8mb4" pytest
```

[测试方法](https://github.com/eavekit/eavekit/blob/main/docs/test-a-plugin.md) · [发版方法](https://github.com/eavekit/eavekit/blob/main/docs/release.md)

## 许可证

[Apache-2.0](LICENSE)

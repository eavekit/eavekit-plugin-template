<img src="docs/banner.svg" width="100%" alt="插件模板：新插件，从这里搬进来">

# 插件模板

新插件，从这里搬进来。表、接口、权限、设置、定时任务、测试和发版都摆好了，换上你自己的就能住。

## 三步搬家

1. 点右上角的 **Use this template**，新仓库叫 `eavekit-plugin-短名`，打上标签 `eavekit-plugin`，克隆下来。
2. 换成自己的名字。短名只用小写字母、数字和下划线，发布后不能改：

   ```bash
   python rename.py drinks 茶水间
   ```

3. 装好，测一遍：

   ```bash
   pip install vendor/*.whl
   pip install --find-links vendor -e '.[dev]'
   pytest && (cd web && node --test)
   ```

接着照[怎么写一个插件](https://github.com/eavekit/eavekit/blob/main/docs/write-a-plugin.md)往下盖。

## 屋里的摆设

```text
README.md           介绍和说明，就这一份
pyproject.toml      名字、版本、依赖
eavekit_example/    后端，图标 icon.svg 也放这里
web/                前端
tests/              测试，照着改，假站点由框架带着
docs/               头图，和 README 放不下的长文
vendor/             框架的安装包
.github/workflows/  引用公用的检查
```

下面是一份写好的说明，改名以后就成了你的 `README.md`，写法见[插件的说明怎么写](https://github.com/eavekit/eavekit/blob/main/docs/plugin-readme.md)。

许可证：[Apache-2.0](LICENSE)。用模板建出来的插件归你，许可证自己选：换掉或删掉两份 `LICENSE`，再改 `pyproject.toml` 和 `web/package.json` 里的 `license`。

<!-- 新插件的说明从这里开始 -->

# 示例

一句话的小本子，给新插件当样板。

## 做什么

- 随手记一条短的，列出来看
- 记满了会说一声，不会悄悄丢掉
- 空的每小时自己清掉

不做的：分类、附件、分享。

## 安装和开关

```bash
pip install vendor/*.whl
```

```python
kit = Kit(Site(), [Example()])
```

要协议 0.1、框架 0.1.25。数据库用 SQLite、PostgreSQL、MySQL 8 或 MariaDB 都行，不用参数。

不要它：从清单里去掉，重启。

## 依赖

没有。

## 设置

| 键 | 名字 | 默认 | 说明 |
|---|---|---|---|
| `example_max` | 最大条数 | 100 | 达到后不能再添加，0 到 10000 |

## 权限

| 键 | 能做什么 | 建议给谁 |
|---|---|---|
| `example:edit` | 添加示例 | 普通成员 |

## 接口

| 接口 | 谁能调 | 做什么 |
|---|---|---|
| `GET /example` | 登录 | 列出来 |
| `POST /example` | `example:edit` | 写一条，内容放在请求体的 `text`，最多 200 字，满了回 409 |

## 数据表

| 表 | 存什么 | 有没有个人信息 |
|---|---|---|
| `example_items` | 内容、谁写的 | 有，内容是人写的 |

每小时清掉空的。

## 停用和移除

去掉插件后表还在，重新装上照常用。不再要了，先备份，再删 `example_items` 表。

## 升级记录

### 0.1.0

第一版，没有升级步骤。

## 动手改

```bash
pip install vendor/*.whl
pip install --find-links vendor -e '.[dev]'
pytest && (cd web && node --test)
```

换成 PostgreSQL、MySQL 再测一遍。它会清空那个库，只能指向空库：

```bash
EAVEKIT_TEST_DB=postgresql+psycopg://用户:密码@127.0.0.1/空库 pytest
EAVEKIT_TEST_DB="mysql+pymysql://用户:密码@127.0.0.1/空库?charset=utf8mb4" pytest
```

[怎么测](https://github.com/eavekit/eavekit/blob/main/docs/test-a-plugin.md) · [怎么发版](https://github.com/eavekit/eavekit/blob/main/docs/release.md)

"""用模板建好仓库以后跑一次，把 example 换成你的插件，跑完会删掉自己。中途出错了，照样再跑一次就行。

python rename.py 短名 中文名
短名只用小写字母、数字和下划线，例如 notes。它会用在权限、设置、表和接口的名字里，发布后不能改。
"""
import re
import subprocess
import sys
from pathlib import Path

name, title = sys.argv[1:3]
if not re.fullmatch(r"[a-z][a-z0-9_]{0,39}", name) or name == "example":
    sys.exit("短名只用小写字母、数字和下划线，不能还叫 example")
if name in ("site", "approvals", "project", "monitor", "menu", "file"):
    sys.exit(f"{name} 是留给站点或公用的，换一个")
kind, dash = "".join(p.title() for p in name.split("_")), name.replace("_", "-")
root = Path(__file__).parent
done = [Path(__file__), root / ".github/workflows/rename.yml"]  # 只在改名时用，最后删掉
listed = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=root, capture_output=True, text=True)
if listed.returncode:
    sys.exit("这里不是 git 仓库，先运行 git init，再来一次")
# 头图和前半截说明是模板自己的，新插件画好自己的头图再加回来
(root / "docs/banner.svg").unlink(missing_ok=True)
for page, mark in (("README.md", "新插件的说明从这里开始"), ("README.en.md", "The new plugin's README starts here")):
    readme = root / page
    readme.write_text(readme.read_text("utf-8").split(f"<!-- {mark} -->\n\n", 1)[-1], "utf-8")
# 仓库在谁名下，从 git 的 origin 看。看不出来就先留着，最后说一声
where = subprocess.run(["git", "remote", "get-url", "origin"], cwd=root, capture_output=True, text=True).stdout.strip()
owner = (re.search(r"[/:]([\w.-]+)/[\w.-]+?/?$", where) or [None, None])[1]
files = [root / f for f in listed.stdout.splitlines() if not f.startswith("vendor/") and not f.endswith("LICENSE") and root / f not in done]
for file in [f for f in files if f.is_file()]:
    text = file.read_text("utf-8")
    for slash in ("/", "%2F"):  # 后一种在徽标的地址里
        text = text.replace(f"eavekit{slash}eavekit-plugin-example", f"{owner or 'eavekit'}{slash}eavekit-plugin-{dash}")
    text = text.replace("  # 账号/仓库名，换成你自己的\n", "\n" if owner else "  # 账号/仓库名，换成你自己的\n")
    text = text.replace("eavekit-example", f"eavekit-{dash}").replace("examplePlugin", f"{kind[0].lower()}{kind[1:]}Plugin")
    file.write_text(text.replace("example", name).replace("Example", kind).replace("示例", title), "utf-8")
for old, new in (("eavekit_example", f"eavekit_{name}"), ("tests/test_example.py", f"tests/test_{name}.py")):
    if (root / old).exists():
        (root / old).rename(root / new)
for file in reversed(done):  # 自己最后删
    file.unlink(missing_ok=True)
print(f"换好了。接着：\n  pip install vendor/*.whl && pip install --find-links vendor -e '.[dev]' && pytest\n  仓库叫 eavekit-plugin-{dash}，加上标签 eavekit-plugin")
if not owner:
    print("  看不出仓库在谁名下，自己把 project 里的账号改对")

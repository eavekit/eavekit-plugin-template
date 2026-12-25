"""每个插件都要过的，一般不用改。"""

import json
import tomllib
from importlib.metadata import entry_points
from pathlib import Path

from eavekit import Kit, check

from eavekit_example import Example

ROOT = Path(__file__).parent.parent


def test_easy_to_maintain(lab):
    assert check.problems(lab.kit) == []


def test_same_version_everywhere():
    here = Example.version
    assert tomllib.loads((ROOT / "pyproject.toml").read_text("utf-8"))["project"]["version"] == f"{here}+eave"
    assert json.loads((ROOT / "web/package.json").read_text("utf-8"))["version"] == here
    assert f"protocol: '{Example.protocol}'" in (ROOT / "web/index.js").read_text("utf-8")


def test_can_be_made_without_arguments():
    """以后要能在后台安装，创建时不能要参数。站点非传不可的，删掉这条，并在说明里写清楚。"""
    assert Example().name == "example"


def test_can_be_found():
    """后台安装靠安装包里的入口点找到插件类。"""
    here = [e for e in entry_points(group="eavekit.plugins") if e.name == Example.name]
    assert [e.load() for e in here] == [Example]


def test_upgrade_twice_and_stop_twice(lab):
    lab.kit.prepare()
    lab.kit.check()
    lab.kit.stop()
    lab.kit.start()
    assert Kit(lab.site, [Example()]).pending() == []

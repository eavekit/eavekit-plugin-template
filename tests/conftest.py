import pytest
from eavekit import testing

from eavekit_example import Example


@pytest.fixture
def lab(tmp_path):
    """装好插件的假站点。怎么用见框架文档「怎么测一个插件」。"""
    with testing.lab(tmp_path, Example()) as it:
        yield it

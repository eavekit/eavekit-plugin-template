import pytest
from eavekit import Refuse, check, i18n

from eavekit_example import service


def test_write_and_read(lab):
    me = lab.client("example:edit")
    assert me.post("/example", json={"text": "一"}).status_code == 200
    assert [r["text"] for r in me.get("/example").json()["rows"]] == ["一"]


@pytest.mark.parametrize("who,read,write", [(None, 401, 401), ("", 200, 403), ("example:edit", 200, 200)])
def test_who_may(lab, who, read, write):
    assert lab.client(who).get("/example").status_code == read
    assert lab.client(who).post("/example", json={"text": "x"}).status_code == write


def test_full(lab):
    lab.site.stored["example_max"] = 1
    me = lab.client("example:edit")
    me.post("/example", json={"text": "一"})
    got = me.post("/example", json={"text": "二"})
    assert got.status_code == 409 and "最多 1 条" in got.json()["detail"]


def test_in_english(lab):
    """同一个接口按请求头换语言。站点没开英文时仍是中文。"""
    lab.site.stored["example_max"] = 0
    me = lab.client("example:edit")
    ask = {"json": {"text": "a"}, "headers": {"accept-language": "en-US,en;q=0.9"}}
    assert "最多 0 条" in me.post("/example", **ask).json()["detail"]
    lab.site.languages = ("zh-CN", "en")
    assert me.post("/example", **ask).json()["detail"] == "The limit of 0 has been reached. Delete some items first."
    assert [i18n.local(x.name, "en") for x in lab.kit.settings] == ["Maximum items"]


def test_too_long_is_refused(lab):
    """不悄悄截断。别的插件直接调函数也一样。"""
    me = lab.client("example:edit")
    assert me.post("/example", json={"text": "长" * 200}).status_code == 200
    assert {me.post("/example", json={"text": t}).status_code for t in ("", "长" * 201)} == {422}
    with lab.site.session() as db, pytest.raises(Refuse, match="200"):
        service.add(db, 1, "长" * 201, 9)


def test_trim(lab):
    with lab.site.session() as db:
        service.add(db, 1, "", 9)
        service.add(db, 1, "留着", 9)
        db.commit()
        lab.kit.run_tasks(db)
        assert [r["text"] for r in service.rows(db)] == ["留着"]


def test_functions_do_not_commit(lab):
    """给别的插件用的函数，提交由调用的一方来。"""
    with lab.site.session() as db, check.no_commit(db):
        service.add(db, 1, "一", 9)
        with pytest.raises(Refuse):
            service.add(db, 1, "二", 1)
        service.trim(db)

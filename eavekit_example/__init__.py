"""示例插件：记几条短便签。声明和接线放这里，表在 store.py，做事的函数在 service.py，文字在 locales/。"""

from eavekit import Permission, Plugin, Setting, Task
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field

from . import service, store
from .text import T


class ItemIn(BaseModel):
    """写的内容放在请求体里，不放网址：网址会留在服务器的访问日志里。"""
    model_config = ConfigDict(extra="forbid")
    text: str = Field(min_length=1, max_length=store.LONGEST)


class Example(Plugin):
    name = "example"
    title = "示例"  # 打包工具读源码，这里直接写中文，和 locales/zh-CN.json 的 plugin.title 一样
    tags = ("工具",)
    protocol = "0.1"
    version = "0.1.0"
    project = "eavekit/eavekit-plugin-example"  # 账号/仓库名，换成你自己的
    metadata = store.meta
    permissions = (Permission("example:edit", T("perm.edit"), T("plugin.title")),)
    settings = (Setting("example_max", T("setting.max"), 100, T("setting.max.help"), least=0, most=10_000),)
    tasks = (Task("清理空的示例", "trim", minutes=60, title=T("task.trim")),)

    def trim(self, db):
        service.trim(db)
        db.commit()

    def routers(self):
        host = self.kit.host
        api = APIRouter(prefix="/example")

        @api.get("")
        def some(me=host.user(), db=host.db()):
            """列出来"""
            return {"rows": service.rows(db)}

        @api.post("")
        def add(body: ItemIn, me=host.user("example:edit"), db=host.db()):
            """写一条"""
            new = service.add(db, me.id, body.text, host.setting("example_max"))
            db.commit()
            return {"id": new}

        return [api]

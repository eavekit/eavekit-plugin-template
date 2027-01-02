"""真正做事的函数：不认识 HTTP，也不提交，由接口或定时任务提交。"""

from eavekit import Refuse
from sqlalchemy import delete, func, insert, select

from .store import LONGEST, items
from .text import T


def rows(db) -> list[dict]:
    return [dict(r) for r in db.execute(select(items).order_by(items.c.id)).mappings()]


def add(db, owner: int, text: str, most: int) -> int:
    if len(text) > LONGEST:  # 别的插件也会直接调，不能只靠接口拦
        raise Refuse(T("text.long", most=LONGEST), 422)
    if db.scalar(select(func.count()).select_from(items)) >= most:
        raise Refuse(T("list.full", most=most), 409)
    return db.execute(insert(items).values(owner=owner, text=text)).inserted_primary_key[0]


def trim(db) -> None:
    db.execute(delete(items).where(items.c.text == ""))

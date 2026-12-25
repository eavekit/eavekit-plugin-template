from sqlalchemy import Column, Integer, MetaData, String, Table

LONGEST = 200  # 一条最多几个字

meta = MetaData()
items = Table("example_items", meta, Column("id", Integer, primary_key=True), Column("owner", Integer, nullable=False), Column("text", String(LONGEST), nullable=False))

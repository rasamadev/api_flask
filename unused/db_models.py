from sqlalchemy import MetaData, Table, Column, Integer, String, Date

metadata_obj = MetaData()

robinson_list = Table(
    "robinson_list",
    metadata_obj,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("type", Integer, nullable=False),
    Column("value", String(20)),
    Column("processing_data", Date),
    Column("robinson", Integer, nullable=False)
)
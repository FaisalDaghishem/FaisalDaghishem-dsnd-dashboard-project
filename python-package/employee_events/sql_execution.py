from contextlib import closing
from pathlib import Path
from sqlite3 import connect

import pandas as pd

db_path = Path(__file__).resolve().parent / "employee_events.db"


class QueryMixin:

    def pandas_query(self, sql_query: str, params: tuple = ()) -> pd.DataFrame:
        with closing(connect(db_path)) as connection:
            return pd.read_sql_query(sql_query, connection, params=params)

    def query(self, sql_query: str, params: tuple = ()) -> list:
        with closing(connect(db_path)) as connection:
            return connection.execute(sql_query, params).fetchall()

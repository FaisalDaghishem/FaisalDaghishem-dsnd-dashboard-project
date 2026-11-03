from pathlib import Path
from sqlite3 import connect

import pytest

project_root = Path(__file__).resolve().parents[1]


@pytest.fixture
def db_path():
    return project_root / "python-package" / "employee_events" / "employee_events.db"


def test_db_exists(db_path):
    assert db_path.is_file()


@pytest.fixture
def db_conn(db_path):
    connection = connect(db_path)
    yield connection
    connection.close()


@pytest.fixture
def table_names(db_conn):
    rows = db_conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
    return [row[0] for row in rows]


def test_employee_table_exists(table_names):
    assert "employee" in table_names


def test_team_table_exists(table_names):
    assert "team" in table_names


def test_employee_events_table_exists(table_names):
    assert "employee_events" in table_names

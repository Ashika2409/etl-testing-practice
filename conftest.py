import sqlite3
import pytest
import etl

@pytest.fixture
def conn():
    connection=sqlite3.connect(":memory:")
    etl.create_tables(connection)
    etl.load_sample_source(connection)
    yield connection
    connection.close()

@pytest.fixture
def loaded(conn):
    etl.run_etl(conn)
    return conn



# ETL Testing Practice

A small practice project that tests a mini ETL pipeline with Python, SQLite and pytest.
It is a learning project, not a production pipeline. The goal is to practise how to verify
that data moved correctly from a source table to a target table.

## What the pipeline does

`etl.py` loads orders from a source table (`src_orders`) into a target table (`tgt_orders`):

- **Extract:** read all rows from the source.
- **Transform:** make the customer name uppercase, and convert the country name to a
  2-letter code (India -> IN, USA -> US, UK -> GB). Unknown countries become `XX`.
- **Load:** write the cleaned rows into the target.

It is a **full load**: the target is cleared first, so running it again does not create duplicates.

## What the tests check

| Test | What it catches |
|---|---|
| `test_row_count_matches` | Rows lost or added |
| `test_no_missing_rows` | A source row that never reached the target (LEFT JOIN) |
| `test_no_duplicates` | The same order loaded twice |
| `test_amount_matches` | An amount changed on the way |
| `test_sum_amount` | Total amount differs between source and target |
| `test_no_nulls` | Required fields left empty |
| `test_transformational_rules` | Wrong name format or wrong country code, checked for every mapping |
| `test_running_twice_etl_gives_no_duplicates` | The load is not safe to re-run |

Each test gets a fresh in-memory database from a pytest fixture (`conftest.py`), so tests do not
affect each other.

## How I checked the tests themselves

A test that cannot fail proves nothing, so I broke the pipeline on purpose and checked that the
tests noticed. For example: dropping a row, using a wrong country code, leaving a code empty,
inflating an amount, and removing the step that clears the target.
This found problems in my own tests, such as a join condition on the wrong table and a
`= NULL` comparison that can never match, and I fixed them.

One real finding: without clearing the target first, running the load twice doubled the data.
A test that runs the pipeline twice caught it.

## Project files

```
etl.py            the pipeline: create_tables, load_sample_source, run_etl
conftest.py       shared pytest fixtures (conn, loaded)
test_etl.py       the tests
requirements.txt  dependencies
```

## How to run

```
pip install -r requirements.txt
pytest -v
```

To see print output while debugging, use `pytest -v -s`.

## Limitations and next steps

- Small sample data (4 rows) and SQLite, not a real warehouse.
- Next: an incremental load (load only new or changed rows using a watermark) with its own tests,
  partition checks, and a CI file to run the tests automatically on every push.
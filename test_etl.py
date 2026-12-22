def test_row_count_matches(loaded):
    source = loaded.execute("SELECT count(*) from src_orders").fetchone()[0]
    target = loaded.execute("SELECT count(*) from tgt_orders").fetchone()[0]
    assert source == target

def test_no_missing_rows(loaded):
    query = """
    
    SELECT s.order_id from src_orders s
    LEFT JOIN tgt_orders t on 
    s.order_id = t.order_id
    where t.order_id is NULL
    """

    missing = loaded.execute(query).fetchall()
    assert missing == []

def test_no_duplicates(loaded):
    query = """ 
    SELECT order_id, count(*)
    from tgt_orders t
    group by order_id
    having count(*) > 1
    
    """

    duplicates = loaded.execute(query).fetchall()
    assert duplicates == []

def test_amount_matches(loaded):
    query = """ 
    
    SELECT s.order_id, s.amount, t.amount
    from src_orders s LEFT JOIN tgt_orders t ON
    s.order_id = t.order_id
    WHERE s.amount != t.amount
    """

    amount_matches = loaded.execute(query).fetchall()
    assert amount_matches == []

def test_sum_amount(loaded):
    source = loaded.execute("SELECT sum(amount) from src_orders").fetchall()
    target = loaded.execute("SELECT sum(amount) from tgt_orders").fetchall()

    assert source == target

def test_no_nulls(loaded):
    query = """
    SELECT count(*) from tgt_orders t
    WHERE customer is NULL or amount is NULL or COUNTRY_CODE is NULL
    """

    nulls = loaded.execute(query).fetchone()[0]
    assert nulls == 0

def test_transformational_rules(loaded):
    query = """

    SELECT order_id,customer,amount,country_code from tgt_orders t
    ORDER BY order_id
    """
    rules = loaded.execute(query).fetchall()

    assert rules[0] == (1,'ABC',100,'IN')
    assert rules[1] == (2,'DEF',200,'IN')
    assert rules[2] == (3,'GHI',300,'US')
    assert rules[3] == (4,'JKL',400,'GB')       # add this line

def test_running_twice_etl_gives_no_duplicates(loaded):
    import etl
    etl.run_etl(loaded)
    count = loaded.execute("SELECT count(*) from tgt_orders").fetchone()[0]

    assert count == 4
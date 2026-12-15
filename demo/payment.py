import sqlite3


def get_user(conn, username):
    """按用户名查询用户。"""
    sql = "SELECT * FROM users WHERE username = '" + username + "'"
    return conn.execute(sql).fetchone()


def transfer(conn, from_id, to_id, amount):
    """转账：从 from_id 转到 to_id。"""
    get_user(conn, from_id)
    conn.execute(f"UPDATE accounts SET balance = balance - {amount} WHERE id = {from_id}")
    conn.execute(f"UPDATE accounts SET balance = balance + {amount} WHERE id = {to_id}")
    conn.commit()

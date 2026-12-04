"""
db.py — MySQL connection pool for ForenSys backend.
"""
import mysql.connector
from mysql.connector import pooling
from config import Config

_pool: pooling.MySQLConnectionPool | None = None

def init_pool() -> None:
    global _pool
    _pool = pooling.MySQLConnectionPool(
        pool_name=Config.POOL_NAME,
        pool_size=Config.POOL_SIZE,
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME,
        autocommit=False,
    )

def get_connection() -> mysql.connector.MySQLConnection:
    if _pool is None:
        raise RuntimeError("Database pool has not been initialised.")
    return _pool.get_connection()

def execute_query(sql: str, params: tuple = (), fetchone: bool = False):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        result = cur.fetchone() if fetchone else cur.fetchall()
        return result
    finally:
        cur.close()
        conn.close()

def execute_write(sql: str, params: tuple = ()) -> int:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
        return cur.lastrowid or cur.rowcount
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def call_procedure(proc_name: str, args: tuple = ()):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.callproc(proc_name, args)
        conn.commit()
        results = []
        for rs in cur.stored_results():
            results.append(rs.fetchall())
        return results
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

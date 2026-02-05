import mysql.connector
from mysql.connector import pooling
from app.core.config import DB_HOST, DB_PORT, DB_USER, DB_PASS, DB_NAME

pool = pooling.MySQLConnectionPool(
    pool_name="emp_pool",
    pool_size=5,
    host=DB_HOST,
    port=DB_PORT,
    user=DB_USER,
    password=DB_PASS,
    database=DB_NAME
)

def get_conn():
    return pool.get_connection()
import mysql.connector

def get_sql_connection():
  # Return a fresh connection per request to avoid stale/shared connection issues.
  return mysql.connector.connect(
      user='root',
      password='12345678',
      database='grocerystore',
      connection_timeout=5
  )

import psycopg2

def get_connection():
    return psycopg2.connect("dbname=faceidx user=postgres password=postgres host=db")

def upsert_identity(emp_code, full_name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
      INSERT INTO identities(emp_code, full_name)
      VALUES(%s,%s)
      ON CONFLICT (emp_code) DO UPDATE SET full_name=EXCLUDED.full_name
      RETURNING id;
    """, (emp_code, full_name))
    identity_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return str(identity_id)  # Convert UUID to string

def get_identity_name(identity_id):
    if not identity_id:
        return None
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
      SELECT full_name FROM identities WHERE id = %s;
    """, (identity_id,))
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result[0] if result else None

import psycopg2

def upsert_identity(emp_code, full_name):
    conn = psycopg2.connect("dbname=faceidx user=postgres password=postgres host=db")
    cur = conn.cursor()
    cur.execute("""
      INSERT INTO identities(emp_code, full_name)
      VALUES(%s,%s)
      ON CONFLICT (emp_code) DO UPDATE SET full_name=EXCLUDED.full_name
      RETURNING id;
    """, (emp_code, full_name))
    identity_id = cur.fetchone()[0]
    conn.commit()
    return identity_id

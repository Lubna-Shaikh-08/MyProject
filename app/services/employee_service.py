from app.db.connection import get_conn

def create_employee(name, email, department, salary):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(
            "INSERT INTO employees (name, email, department, salary) VALUES (%s, %s, %s, %s)",
            (name, email, department, salary)
        )
        conn.commit()
        emp_id = cur.lastrowid
        cur.execute("SELECT id, name, email, department, salary FROM employees WHERE id=%s", (emp_id,))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()

def list_employees():
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, name, email, department, salary FROM employees ORDER BY id DESC")
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()

def get_employee(emp_id: int):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT id, name, email, department, salary FROM employees WHERE id=%s", (emp_id,))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()

def update_employee(emp_id: int, name=None, department=None, salary=None):
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    try:
        fields = []
        vals = []

        if name is not None:
            fields.append("name=%s"); vals.append(name)
        if department is not None:
            fields.append("department=%s"); vals.append(department)
        if salary is not None:
            fields.append("salary=%s"); vals.append(salary)

        if not fields:
            return get_employee(emp_id)

        vals.append(emp_id)
        sql = f"UPDATE employees SET {', '.join(fields)} WHERE id=%s"
        cur.execute(sql, tuple(vals))
        conn.commit()
        return get_employee(emp_id)
    finally:
        cur.close()
        conn.close()

def delete_employee(emp_id: int):
    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM employees WHERE id=%s", (emp_id,))
        conn.commit()
        return cur.rowcount > 0
    finally:
        cur.close()
        conn.close()
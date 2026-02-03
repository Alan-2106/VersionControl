import pyodbc

def get_connection():
    return pyodbc.connect('DRIVER={SQL Server};SERVER=%s;DATABASE=%s;UID=%s;PWD=%s'%('172.25.28.202','test','test','test')) 
    # return pyodbc.connect(
        # 'DRIVER={ODBC Driver 17 for SQL Server};'
        # 'SERVER=172.25.28.202,1433;'  # hoặc IP: 192.168.x.x,1433
        # 'DATABASE=test;'
        # 'UID=test;'      # nếu dùng SQL Authentication
        # 'PWD=test;'     # nếu dùng SQL Authentication
    # )

def check_login(empno, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, purview, Dept FROM VersionControlLoginName WHERE empno=? AND password=?", (empno, password))
    result = cursor.fetchone()
    conn.close()
    return result

def change_password(empno, old_pw, new_pw):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE VersionControlLoginName SET password=? WHERE empno=? AND password=?", (new_pw, empno, old_pw))
    conn.commit()
    rows = cursor.rowcount
    conn.close()
    return rows > 0

def search_by_pn(pn, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"SELECT * FROM {table} WHERE PN=? order by datatime desc"
    cursor.execute(sql, (pn,))
    result = cursor.fetchall()
    conn.close()
    return result

def update_record(pn, hw, sw, remark, mfgsw, pr, sp, bl, sw_date, ldf, model, idx, wo, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"UPDATE {table} SET PN=?, HW=?, SW=?, REMARK=?, MFGSW=?, PRODUCTION_IMAGE=?, SHIPPING_IMAGE=?, BOOTLOADER=?, SW_BUILD_DATE=?, LAST_DLOAD_FILE=?, MODEL=?, WORK_ORDER=? WHERE idx=?"
    cursor.execute(sql, (pn, hw, sw, remark, mfgsw, pr, sp, bl, sw_date, ldf, model, wo, idx))
    conn.commit()
    conn.close()

def upload_record(pn, hw, sw, remark, empno, pr, sp, mfgsw, bl, sw_date, ldf, model, wo, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"INSERT INTO {table} (PN, HW, SW, EMPNO, REMARK, MFGSW, PRODUCTION_IMAGE, SHIPPING_IMAGE, BOOTLOADER, SW_BUILD_DATE, LAST_DLOAD_FILE, MODEL, WORK_ORDER)VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
    cursor.execute(sql,(pn, hw, sw, empno, remark, mfgsw, pr, sp, bl, sw_date, ldf, model, wo))
    conn.commit()
    conn.close()

def delete_record(idx, table):
    conn = get_connection()
    cursor = conn.cursor()
    sql = f"DELETE FROM {table} WHERE idx=?"
    cursor.execute(sql, (idx,))
    conn.commit()
    conn.close()

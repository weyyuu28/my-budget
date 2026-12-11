import sqlite3

def init_db():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    # 建立資料表
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            amount REAL,
            category TEXT  
        )
    """)
    conn.commit()
    conn.close()

# 新增消費
def add_expenses(name,amount,category):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

  

    cursor.execute("""
        INSERT INTO expenses (name, amount, category)
        VALUES (?, ?, ?)
    """, (name, amount, category))
    
    conn.commit()
    conn.close()

# 查詢消費
def get_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")

    result = cursor.fetchall()

    conn.close()

    return result

def update_expenses(id, name, amount, category):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET name = ?, amount = ?, category = ?
        WHERE id = ?
    """, (name, amount, category,id))

    conn.commit()
    conn.close()
   
    


def delete_expenses(id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM expenses
        WHERE id = ?
    """, (id,))

    conn.commit()
    conn.close()
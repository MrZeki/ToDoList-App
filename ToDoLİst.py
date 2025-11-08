import sqlite3

conn=sqlite3.connect('C:/Users/zeki/PycharmProjects/TODOLIST/ToDolist.db')
Cursor = conn.cursor()
Cursor.execute(""" CREATE TABLE IF NOT EXISTS TDL(id INTEGER PRIMARY KEY AUTOINCREMENT,Do TEXT,Category TEXT,Priority INTEGER,Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
Cursor.execute(""" CREATE TABLE IF NOT EXISTS comp( id INTEGER,
 Do TEXT,
 Category TEXT,
 Priority INTEGER,
 Date TIMESTAMP)""")
while True:
    print("1-Add Task")
    print("2-Complete Task")
    print("3-Completed Tasks")
    print("4-Delete Task")
    print("5-Exit")
    process = int(input("Process = "))
    if process == 1:
        t = input("Task = ")
        c = input("Category = ")
        print("1-Important")
        print("2-Medium")
        print("3-Normal")
        p = int(input("Priority = "))
        Cursor.execute("INSERT INTO TDL(Do,Category,Priority) Values(?,?,?)", (t, c, p,))
        print("Task is successfully added")
    elif process == 2:
        Cursor.execute("SELECT * FROM TDL")
        p = Cursor.fetchall()
        for i in p:
            print(i)
        cmp=int(input("Which task do you want to complete enter the id = "))
        Cursor.execute("SELECT * FROM TDL WHERE id=?", (cmp,))
        task = Cursor.fetchone()
        Cursor.execute("INSERT INTO comp VALUES(?,?,?,?,?)", task)
        Cursor.execute("DELETE FROM TDL WHERE id=?", (cmp,))

    elif process == 3:
        print("Completed Tasks")
        print("-------------------------------")
        Cursor.execute("SELECT * FROM comp")
        f=Cursor.fetchall()
        for i in f:
            print(i)
    elif process == 4:
        try:
            p = int(input("Which task do you want to delete enter the id = "))
            Cursor.execute(f"DELETE FROM TDL WHERE id = {p}")
            print("Task deleting is successful")
        except sqlite3.OperationalError as e:
            print("Error :",e)
    elif process == 5:
        break
    else:
        print("Something is wrong")

conn.commit()






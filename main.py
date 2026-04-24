# from db import connection
# conn = connection()
# cur = conn.cursor()
# conn.autocommit = True

# cur.execute(
#     "CREATE DATABASE students"
# )
# print("✅")

# cur.execute(
#     """CREATE TABLE students(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100),
#     score INT
#     )"""
# )
# print("ok")

# cur.execute(
    # "INSERT INTO students(name,score) VALUES ('Zafarbek',85),('Abduvaid',100),('Ixlosbek',95),('Xumoyin',97)"
# )

# cur.execute(
#     "SELECT * FROM students ORDER BY(name)"
# )
# rows = cur.fetchall()
# for row in rows:
#     print(row)
# Barcha operatoelar ishlaydi yani :> < =
# ORDER BY | DESC   -   tartiblash(universal) string va INT
# ILIKE 'harf%'  -  harf bilan boshlanadigan qiymatlarni ajratib olish

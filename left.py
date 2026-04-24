# from database import db_connect
# conn = db_connect()
# cur = conn.cursor()
# conn.autocommit = True

# Database yaratish
# cur.execute(
#     "CREATE DATABASE library"
# )
# print("CREATE DATABASE")

# Table yaratish
# cur.execute(
#     """CREATE TABLE books(
#     id SERIAL PRIMARY KEY,
#     boob_name VARCHAR(100)
#     )"""
# )
# cur.execute(
#     """CREATE TABLE authors(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )
#     """
# )
# print("create table")

# Tablega ma'lumot qo'shish
# cur.execute(
#     "INSERT INTO books(boob_name) VALUES('Otgan Kunlar')"
# )

# cur.execute(
#     "SELECT authors.name , books.boob_name FROM authors LEFT JOIN books ON authors.id = books.id"
# )
# rows = cur.fetchall()
# for row in rows:
#     print(row)

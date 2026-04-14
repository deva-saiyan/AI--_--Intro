import oracledb

# Path where you extracted Instant Client
oracledb.init_oracle_client(lib_dir=r"C:\oraclexe\instantclient_23_8")

connect = oracledb.connect(
    user="deva",
    password="deva2003",
    dsn="localhost:1521/XE"
)

oracle = connect.cursor()
oracle.execute("SELECT * FROM dual")
print(oracle.fetchall())


'''oracle.execute("""
    CREATE TABLE student_python (
        student_id NUMBER PRIMARY KEY,
        name VARCHAR2(100),
        age NUMBER
    )
""")'''

print("Table created successfully.")


'''oracle.execute("INSERT INTO student_python VALUES (:1, :2, :3)", (1, "Deva", 20))
oracle.execute("INSERT INTO student_python VALUES (:1, :2, :3)", (2, "Kumar", 22))
'''
# Commit changes (otherwise they won’t persist!)
conn.commit()
print("Data inserted successfully.")



oracle.execute("SELECT * FROM student_python")
rows = oracle.fetchall()
for row in rows:
    print(row)


oracle.execute("UPDATE student_python SET age = :1 WHERE student_id = :2", (25, 1))
conn.commit()
print("Record updated.")


oracle.execute("DELETE FROM student_python WHERE student_id = :1", (2,))
conn.commit()
print("Record deleted.")


oracle.execute("select * from student_python where age=20")
print("Table dropped.")


oracle.execute("SELECT * FROM student_python")
rows = oracle.fetchall()
for row in rows:
    print(row)


print('')
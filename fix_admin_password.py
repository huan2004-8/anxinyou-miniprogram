import pymysql

config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'root',
    'database': 'anxinyou',
    'charset': 'utf8mb4'
}

conn = pymysql.connect(**config)
cursor = conn.cursor()

cursor.execute("UPDATE admins SET password_hash = '63a9f0ea7bb98050796b649e85481845' WHERE username = 'admin'")
conn.commit()
print('密码更新成功')
cursor.close()
conn.close()
import pymysql

# 数据库连接配置
config = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'root',
    'database': 'anxinyou',
    'charset': 'utf8mb4'
}

# 创建数据库连接
conn = pymysql.connect(**config)
cursor = conn.cursor()

# 删除其他用户（保留王叔叔 id=6）
cursor.execute("DELETE FROM emergency_contacts WHERE user_id IN (4, 5)")
cursor.execute("DELETE FROM favorites WHERE user_id IN (4, 5)")
cursor.execute("DELETE FROM trips WHERE user_id IN (4, 5)")
cursor.execute("DELETE FROM user_tour_signups WHERE user_id IN (4, 5)")
cursor.execute("DELETE FROM messages WHERE receiver_id IN (4, 5)")
cursor.execute("DELETE FROM users WHERE id IN (4, 5)")

print("已删除张爷爷和李奶奶的相关数据")

# 更新王叔叔的用户信息
cursor.execute("""
UPDATE users SET 
    nickname = '王叔叔',
    phone = '13711223344',
    age = 58,
    health_status = '糖尿病',
    walking_distance = 2500,
    rest_frequency = 3
WHERE id = 6
""")
print("已更新王叔叔的用户信息")

# 更新王叔叔的紧急联系人
cursor.execute("""
UPDATE emergency_contacts SET 
    name = '王磊',
    phone = '13711223345',
    relationship = '儿子',
    is_default = 1
WHERE user_id = 6
""")
print("已更新王叔叔的紧急联系人")

# 提交事务
conn.commit()
print("\n数据库更新完成！")

# 关闭连接
cursor.close()
conn.close()

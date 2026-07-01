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

# 先删除表（如果存在）
cursor.execute("DROP TABLE IF EXISTS users")

# 创建用户表
cursor.execute("""
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    openid VARCHAR(100) UNIQUE NOT NULL,
    nickname VARCHAR(50) NOT NULL,
    avatar_url VARCHAR(255),
    phone VARCHAR(20) UNIQUE,
    age INT,
    health_status VARCHAR(200),
    walking_distance INT DEFAULT 500,
    rest_frequency INT DEFAULT 30,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入王叔叔的数据
cursor.execute("""
INSERT INTO users (id, openid, nickname, avatar_url, phone, age, health_status, walking_distance, rest_frequency) 
VALUES (6, 'oGHI345jk1678', '王叔叔', 'https://example.com/avatar3.jpg', '13711223344', 58, '糖尿病', 2500, 3);
""")

conn.commit()
print("数据库创建成功！")
cursor.close()
conn.close()

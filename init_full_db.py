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

# 创建用户表
cursor.execute("DROP TABLE IF EXISTS users")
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

# 创建紧急联系人表
cursor.execute("DROP TABLE IF EXISTS emergency_contacts")
cursor.execute("""
CREATE TABLE emergency_contacts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    relationship VARCHAR(20) NOT NULL,
    is_default TINYINT(1) DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入紧急联系人数据
cursor.execute("""
INSERT INTO emergency_contacts (user_id, name, phone, relationship, is_default) 
VALUES (6, '王磊', '13711223345', '儿子', 1);
""")

# 创建酒店表
cursor.execute("DROP TABLE IF EXISTS hotels")
cursor.execute("""
CREATE TABLE hotels (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(255) NOT NULL,
    city VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    price_per_night DECIMAL(10,2) NOT NULL,
    rating DECIMAL(3,1) DEFAULT 0.0,
    elderly_friendly TINYINT(1) DEFAULT 1,
    facilities TEXT,
    images TEXT,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入酒店数据
cursor.execute("""
INSERT INTO hotels VALUES 
(6, '松鹤楼养老酒店', '上海市浦东新区芳甸路300号', '上海', '021-68888888', 688.00, 4.8, 1, '无障碍通道,电梯,医护站,营养餐厅', 'https://example.com/hotel1.jpg', '专为老年人设计的舒适酒店', NOW(), NOW()),
(7, '颐和康养中心', '北京市朝阳区北苑路58号', '北京', '010-84888888', 888.00, 4.9, 1, '智能呼叫系统,康复理疗室,花园散步道', 'https://example.com/hotel2.jpg', '五星级康养服务', NOW(), NOW()),
(8, '江南水乡民宿', '苏州市姑苏区平江路25号', '苏州', '0512-67888888', 398.00, 4.5, 0, '临河观景,免费茶室', 'https://example.com/hotel3.jpg', '适合喜欢安静的老人', NOW(), NOW()),
(9, '海滨疗养酒店', '三亚市海棠湾北路1号', '三亚', '0898-88668888', 1280.00, 4.9, 1, '私人沙滩,医疗中心,恒温泳池', 'https://example.com/hotel4.jpg', '冬季候鸟老人首选', NOW(), NOW());
""")

# 创建民宿表
cursor.execute("DROP TABLE IF EXISTS homestays")
cursor.execute("""
CREATE TABLE homestays (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    address VARCHAR(255),
    phone VARCHAR(20),
    price_per_night DECIMAL(10,2) NOT NULL,
    rating DECIMAL(3,1) DEFAULT 0.0,
    elderly_friendly TINYINT(1) DEFAULT 1,
    distance VARCHAR(100),
    host VARCHAR(50),
    feature VARCHAR(200),
    facilities TEXT,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入民宿数据
cursor.execute("""
INSERT INTO homestays VALUES 
(101, '田园牧歌民宿', '北京', '北京市郊区田园路88号', '13800138001', 158.00, 4.9, 1, '乡村田园', '张阿姨', '农家饭菜', '菜园采摘,农家厨房,庭院休息', '位于北京郊区，空气清新', NOW(), NOW()),
(102, '山水人家民宿', '北京', '北京市怀柔区山水路168号', '13800138002', 168.00, 4.8, 1, '依山傍水', '李叔叔', '山景房', '山景阳台,观景露台,免费停车', '依山傍水，风景秀丽', NOW(), NOW()),
(103, '四合院民宿', '北京', '北京市东城区胡同深处', '13800138003', 198.00, 4.9, 1, '胡同深处', '王奶奶', '老北京风情', '四合院建筑,传统家具,胡同游览', '原汁原味的老北京四合院', NOW(), NOW()),
(104, '温馨小院民宿', '北京', '北京市顺义区温馨路66号', '13800138004', 148.00, 4.7, 1, '郊区安静', '赵阿姨', '菜园采摘', '有机菜园,农家小院,宠物友好', '温馨的农家小院', NOW(), NOW()),
(105, '香山人家民宿', '北京', '北京市海淀区香山脚下', '13800138005', 188.00, 4.8, 1, '香山脚下', '孙叔叔', '登山便利', '登山向导,休息茶室,观景平台', '位于香山脚下', NOW(), NOW()),
(106, '运河人家民宿', '北京', '北京市通州区运河边', '13800138006', 155.00, 4.6, 1, '运河边', '周阿姨', '河边散步', '运河观景,垂钓平台,早餐供应', '紧邻运河', NOW(), NOW());
""")

# 创建旅游团表
cursor.execute("DROP TABLE IF EXISTS tour_groups")
cursor.execute("""
CREATE TABLE tour_groups (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL,
    start_date DATE NOT NULL,
    duration INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    max_capacity INT NOT NULL,
    current_count INT DEFAULT 0,
    description TEXT,
    itinerary TEXT,
    images TEXT,
    status VARCHAR(20) DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入旅游团数据
cursor.execute("""
INSERT INTO tour_groups VALUES 
(1, '海南暖冬疗养团', '三亚', '2025-12-10', 7, 3999.00, 20, 3, '为老年人定制的慢节奏疗养之旅', 'Day1:接机入住酒店', 'https://example.com/tour1.jpg', 'active', NOW(), NOW()),
(2, '北京文化养生游', '北京', '2025-11-05', 5, 2899.00, 15, 2, '故宫、颐和园，入住康养酒店', 'Day1:故宫深度游览', 'https://example.com/tour2.jpg', 'active', NOW(), NOW()),
(3, '苏州园林休闲团', '苏州', '2025-10-20', 4, 1899.00, 10, 1, '慢游园林，品苏式早茶', 'Day1:拙政园、狮子林', 'https://example.com/tour3.jpg', 'finished', NOW(), NOW());
""")

# 创建行程表
cursor.execute("DROP TABLE IF EXISTS trips")
cursor.execute("""
CREATE TABLE trips (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    origin VARCHAR(100) NOT NULL,
    destination VARCHAR(100) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    route_details TEXT,
    status VARCHAR(20) DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入行程数据
cursor.execute("""
INSERT INTO trips VALUES 
(6, 6, '广州', '三亚', '2025-12-20', '2025-12-27', '飞机直飞三亚，参加旅行团', 'planning', NOW(), NOW());
""")

# 创建收藏表
cursor.execute("DROP TABLE IF EXISTS favorites")
cursor.execute("""
CREATE TABLE favorites (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    favorite_type VARCHAR(20) NOT NULL,
    favorite_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入收藏数据
cursor.execute("""
INSERT INTO favorites VALUES 
(11, 6, 'tour_group', 1, NOW()),
(12, 6, 'hotel', 7, NOW());
""")

# 创建用户旅游团报名表
cursor.execute("DROP TABLE IF EXISTS user_tour_signups")
cursor.execute("""
CREATE TABLE user_tour_signups (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    tour_group_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'pending',
    sign_up_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (tour_group_id) REFERENCES tour_groups(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入报名数据
cursor.execute("""
INSERT INTO user_tour_signups VALUES 
(23, 6, 1, 'cancelled', '2025-05-03 11:00:00');
""")

# 创建管理员表
cursor.execute("DROP TABLE IF EXISTS admins")
cursor.execute("""
CREATE TABLE admins (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    role VARCHAR(20) DEFAULT 'admin',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
""")

# 插入管理员数据
cursor.execute("""
INSERT INTO admins VALUES (1, 'admin', 'root', '系统管理员', '13800000000', 'super_admin', NOW(), NOW());
""")

conn.commit()
print("数据库创建成功！所有表和数据已初始化完成。")
cursor.close()
conn.close()

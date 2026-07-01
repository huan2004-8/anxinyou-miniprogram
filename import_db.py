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

# 关闭外键约束
cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

# 删除所有表（按外键依赖顺序）
tables_to_drop = [
    'messages', 'favorites', 'trips', 'user_tour_signups',
    'emergency_contacts', 'tour_groups', 'hotels', 'homestays', 
    'users', 'admins', 'system_settings'
]

for table in tables_to_drop:
    try:
        cursor.execute(f"DROP TABLE IF EXISTS `{table}`")
        print(f"Dropped table: {table}")
    except Exception as e:
        print(f"Error dropping {table}: {e}")

# 创建管理员表
cursor.execute("""
CREATE TABLE `admins` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `name` varchar(50) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `role` varchar(20) DEFAULT 'admin',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='管理员表'
""")
cursor.execute("INSERT INTO `admins` VALUES (1, 'admin', 'root', '系统管理员', '110', 'super_admin', NOW(), NOW())")
print("Created table: admins")

# 创建用户表
cursor.execute("""
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `openid` varchar(100) NOT NULL,
  `nickname` varchar(50) NOT NULL,
  `avatar_url` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `health_status` varchar(200) DEFAULT NULL,
  `walking_distance` int DEFAULT 500,
  `rest_frequency` int DEFAULT 30,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `openid` (`openid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表'
""")
cursor.execute("""
INSERT INTO `users` VALUES 
(4, 'oABC123def456', '张爷爷', 'https://example.com/avatar1.jpg', '13812345678', 72, '高血压', 3000, 1, NOW(), NOW()),
(5, 'oDEF789ghi012', '李奶奶', 'https://example.com/avatar2.jpg', '13987654321', 68, '良好', 5000, 2, NOW(), NOW()),
(6, 'oGHI345jk1678', '王叔叔', 'https://example.com/avatar3.jpg', '13711223344', 58, '糖尿病', 2500, 3, NOW(), NOW())
""")
print("Created table: users")

# 创建紧急联系人表
cursor.execute("""
CREATE TABLE `emergency_contacts` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `name` varchar(50) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `relationship` varchar(20) NOT NULL,
  `is_default` tinyint(1) DEFAULT 0,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `emergency_contacts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='紧急联系人表'
""")
cursor.execute("""
INSERT INTO `emergency_contacts` VALUES 
(12, 4, '张翠花', '13812345679', '老伴', 1, NOW()),
(13, 4, '张建国', '13812345680', '儿子', 0, NOW()),
(14, 5, '李永强', '13987654322', '儿子', 1, NOW()),
(15, 5, '李秀英', '13987654323', '女儿', 0, NOW()),
(16, 6, '王磊', '13711223345', '儿子', 1, NOW())
""")
print("Created table: emergency_contacts")

# 创建酒店表
cursor.execute("""
CREATE TABLE `hotels` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `address` varchar(255) NOT NULL,
  `city` varchar(50) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `price_per_night` decimal(10,2) NOT NULL,
  `rating` decimal(3,1) DEFAULT 0.0,
  `elderly_friendly` tinyint(1) DEFAULT 1,
  `facilities` text,
  `images` text,
  `description` text,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='酒店表'
""")
cursor.execute("""
INSERT INTO `hotels` VALUES 
(6, '松鹤楼养老酒店', '上海市浦东新区芳甸路300号', '上海', '021-68888888', 688.00, 4.8, 1, '无障碍通道,电梯,医护站,营养餐厅', 'https://example.com/hotel1.jpg', '专为老年人设计的舒适酒店，配备专业护理人员。', NOW(), NOW()),
(7, '颐和康养中心', '北京市朝阳区北苑路58号', '北京', '010-84888888', 888.00, 4.9, 1, '智能呼叫系统,康复理疗室,花园散步道', 'https://example.com/hotel2.jpg', '五星级康养服务，提供个性化健康管理。', NOW(), NOW()),
(8, '江南水乡民宿', '苏州市姑苏区平江路25号', '苏州', '0512-67888888', 398.00, 4.5, 0, '临河观景,免费茶室', 'https://example.com/hotel3.jpg', '适合喜欢安静的老人，但需上下楼梯。', NOW(), NOW()),
(9, '海滨疗养酒店', '三亚市海棠湾北路1号', '三亚', '0898-88668888', 1280.00, 4.9, 1, '私人沙滩,医疗中心,恒温泳池', 'https://example.com/hotel4.jpg', '冬季候鸟老人首选。', NOW(), NOW())
""")
print("Created table: hotels")

# 创建民宿表
cursor.execute("""
CREATE TABLE `homestays` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `city` varchar(50) NOT NULL,
  `address` varchar(255) DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `price_per_night` decimal(10,2) NOT NULL,
  `rating` decimal(3,1) DEFAULT 0.0,
  `elderly_friendly` tinyint(1) DEFAULT 1,
  `distance` varchar(100) DEFAULT NULL,
  `host` varchar(50) DEFAULT NULL,
  `feature` varchar(200) DEFAULT NULL,
  `facilities` text,
  `description` text,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='民宿表'
""")
cursor.execute("""
INSERT INTO `homestays` VALUES 
(101, '田园牧歌民宿', '北京', '北京市郊区田园路88号', '13800138001', 158.00, 4.9, 1, '乡村田园', '张阿姨', '农家饭菜', '菜园采摘,农家厨房,庭院休息', '位于北京郊区，空气清新，提供地道农家饭菜。', NOW(), NOW()),
(102, '山水人家民宿', '北京', '北京市怀柔区山水路168号', '13800138002', 168.00, 4.8, 1, '依山傍水', '李叔叔', '山景房', '山景阳台,观景露台,免费停车', '依山傍水，风景秀丽，适合休闲度假。', NOW(), NOW()),
(103, '四合院民宿', '北京', '北京市东城区胡同深处', '13800138003', 198.00, 4.9, 1, '胡同深处', '王奶奶', '老北京风情', '四合院建筑,传统家具,胡同游览', '原汁原味的老北京四合院，感受传统文化。', NOW(), NOW()),
(104, '温馨小院民宿', '北京', '北京市顺义区温馨路66号', '13800138004', 148.00, 4.7, 1, '郊区安静', '赵阿姨', '菜园采摘', '有机菜园,农家小院,宠物友好', '温馨的农家小院，可以自己采摘新鲜蔬菜。', NOW(), NOW()),
(105, '香山人家民宿', '北京', '北京市海淀区香山脚下', '13800138005', 188.00, 4.8, 1, '香山脚下', '孙叔叔', '登山便利', '登山向导,休息茶室,观景平台', '位于香山脚下，方便登山锻炼，空气清新。', NOW(), NOW()),
(106, '运河人家民宿', '北京', '北京市通州区运河边', '13800138006', 155.00, 4.6, 1, '运河边', '周阿姨', '河边散步', '运河观景,垂钓平台,早餐供应', '紧邻运河，可以散步垂钓，悠闲惬意。', NOW(), NOW())
""")
print("Created table: homestays")

# 创建旅游团表
cursor.execute("""
CREATE TABLE `tour_groups` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `destination` varchar(100) NOT NULL,
  `start_date` date NOT NULL,
  `duration` int NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `max_capacity` int NOT NULL,
  `current_count` int DEFAULT 0,
  `description` text,
  `itinerary` text,
  `images` text,
  `status` varchar(20) DEFAULT 'active',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='旅游团表'
""")
cursor.execute("""
INSERT INTO `tour_groups` VALUES 
(1, '海南暖冬疗养团', '三亚', '2025-12-10', 7, 3999.00, 20, 3, '为老年人定制的慢节奏疗养之旅', 'Day1:接机入住酒店...', '["https://example.com/tour1.jpg"]', 'active', NOW(), NOW()),
(2, '北京文化养生游', '北京', '2025-11-05', 5, 2899.00, 15, 2, '故宫、颐和园，入住康养酒店', 'Day1:故宫游览...', '["https://example.com/tour2.jpg"]', 'active', NOW(), NOW()),
(3, '苏州园林休闲团', '苏州', '2025-10-20', 4, 1899.00, 10, 1, '慢游园林，品苏式早茶', 'Day1:拙政园...', '["https://example.com/tour3.jpg"]', 'finished', NOW(), NOW())
""")
print("Created table: tour_groups")

# 创建行程表
cursor.execute("""
CREATE TABLE `trips` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `origin` varchar(100) NOT NULL,
  `destination` varchar(100) NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `route_details` text,
  `status` varchar(20) DEFAULT 'pending',
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `trips_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='行程表'
""")
cursor.execute("""
INSERT INTO `trips` VALUES 
(4, 4, '北京', '上海', '2025-11-01', '2025-11-05', '北京南站-高铁-上海虹桥，入住松鹤楼酒店', 'planned', NOW(), NOW()),
(5, 5, '杭州', '苏州', '2025-10-25', '2025-10-28', '自驾，途中游览周庄', 'ongoing', NOW(), NOW()),
(6, 6, '广州', '三亚', '2025-12-20', '2025-12-27', '飞机直飞三亚，参加旅行团', 'planning', NOW(), NOW())
""")
print("Created table: trips")

# 创建收藏表
cursor.execute("""
CREATE TABLE `favorites` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `favorite_type` varchar(20) NOT NULL,
  `favorite_id` int NOT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  CONSTRAINT `favorites_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='收藏表'
""")
cursor.execute("""
INSERT INTO `favorites` VALUES 
(7, 4, 'hotel', 6, NOW()),
(8, 4, 'tour_group', 2, NOW()),
(9, 5, 'hotel', 8, NOW()),
(10, 5, 'tour_group', 1, NOW()),
(11, 6, 'tour_group', 1, NOW()),
(12, 6, 'hotel', 7, NOW())
""")
print("Created table: favorites")

# 创建用户旅游团报名表
cursor.execute("""
CREATE TABLE `user_tour_signups` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `tour_group_id` int NOT NULL,
  `status` varchar(20) DEFAULT 'pending',
  `sign_up_time` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `tour_group_id` (`tour_group_id`),
  CONSTRAINT `user_tour_signups_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `user_tour_signups_ibfk_2` FOREIGN KEY (`tour_group_id`) REFERENCES `tour_groups` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户旅游团报名表'
""")
cursor.execute("""
INSERT INTO `user_tour_signups` VALUES 
(21, 4, 1, 'confirmed', '2025-05-01 09:30:00'),
(22, 5, 2, 'pending', '2025-05-02 14:15:00'),
(23, 6, 1, 'cancelled', '2025-05-03 11:00:00'),
(24, 4, 3, 'confirmed', '2025-05-04 10:00:00')
""")
print("Created table: user_tour_signups")

# 创建消息表
cursor.execute("""
CREATE TABLE `messages` (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(100) NOT NULL,
  `content` text NOT NULL,
  `sender_id` int DEFAULT NULL,
  `receiver_id` int DEFAULT NULL,
  `is_broadcast` tinyint(1) DEFAULT 0,
  `is_read` tinyint(1) DEFAULT 0,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `sender_id` (`sender_id`),
  KEY `receiver_id` (`receiver_id`),
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `admins` (`id`) ON DELETE SET NULL,
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='消息表'
""")
cursor.execute("""
INSERT INTO `messages` VALUES 
(13, '欢迎使用安心游', '感谢您注册安心游老年旅游平台，祝您旅途愉快！', 1, 4, 0, 1, NOW()),
(14, '新团上线通知', '海南暖冬疗养团已开放报名，欢迎咨询！', 1, NULL, 1, 0, NOW()),
(15, '行程确认提醒', '您报名的北京文化养生游已确认，请准备好身份证。', 1, 5, 0, 0, NOW()),
(16, '健康提示', '近期气温变化大，请老年朋友注意防寒保暖。', 1, NULL, 1, 0, NOW())
""")
print("Created table: messages")

# 创建系统设置表
cursor.execute("""
CREATE TABLE `system_settings` (
  `id` int NOT NULL AUTO_INCREMENT,
  `setting_key` varchar(50) NOT NULL,
  `setting_value` text,
  `description` varchar(200) DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `setting_key` (`setting_key`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='系统设置表'
""")
cursor.execute("""
INSERT INTO `system_settings` VALUES 
(1, 'site_name', '安心游老年旅游平台', '网站名称', NOW(), NOW()),
(2, 'contact_phone', '400-888-8888', '客服电话', NOW(), NOW()),
(3, 'elderly_default_walking_distance', '500', '老人默认步行距离（米）', NOW(), NOW()),
(4, 'booking_deadline_days', '7', '提前预订天数', NOW(), NOW()),
(5, 'version', '1.0.0', '系统版本', NOW(), NOW())
""")
print("Created table: system_settings")

# 开启外键约束
cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

# 提交事务
conn.commit()
print("\n数据库导入完成！")

# 关闭连接
cursor.close()
conn.close()

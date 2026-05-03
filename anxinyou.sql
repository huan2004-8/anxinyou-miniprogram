/*
 Navicat Premium Data Transfer

 Source Server         : anxinyou
 Source Server Type    : MySQL
 Source Server Version : 80300
 Source Host           : localhost:3306
 Source Schema         : anxinyou

 Target Server Type    : MySQL
 Target Server Version : 80300
 File Encoding         : 65001

 Date: 01/05/2026 19:24:48
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for admins
-- ----------------------------
DROP TABLE IF EXISTS `admins`;
CREATE TABLE `admins`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `password_hash` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT 'admin',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of admins
-- ----------------------------
INSERT INTO `admins` VALUES (1, 'admin', 'root', '系统管理员', '110', 'super_admin', '2026-04-30 18:29:17', '2026-05-01 18:49:17');

-- ----------------------------
-- Table structure for emergency_contacts
-- ----------------------------
DROP TABLE IF EXISTS `emergency_contacts`;
CREATE TABLE `emergency_contacts`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '联系人唯一标识',
  `user_id` int NOT NULL COMMENT '关联用户ID',
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '联系人姓名',
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '联系人手机号',
  `relationship` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '与用户关系',
  `is_default` tinyint(1) NULL DEFAULT 0 COMMENT '是否默认联系人',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  CONSTRAINT `emergency_contacts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '紧急联系人表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of emergency_contacts
-- ----------------------------
INSERT INTO `emergency_contacts` VALUES (12, 4, '张翠花', '13812345679', '老伴', 1, '2026-05-01 19:23:06');
INSERT INTO `emergency_contacts` VALUES (13, 4, '张建国', '13812345680', '儿子', 0, '2026-05-01 19:23:06');
INSERT INTO `emergency_contacts` VALUES (14, 5, '李永强', '13987654322', '儿子', 1, '2026-05-01 19:23:06');
INSERT INTO `emergency_contacts` VALUES (15, 5, '李秀英', '13987654323', '女儿', 0, '2026-05-01 19:23:06');
INSERT INTO `emergency_contacts` VALUES (16, 6, '王磊', '13711223345', '儿子', 1, '2026-05-01 19:23:06');

-- ----------------------------
-- Table structure for favorites
-- ----------------------------
DROP TABLE IF EXISTS `favorites`;
CREATE TABLE `favorites`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '收藏记录唯一标识',
  `user_id` int NOT NULL COMMENT '关联用户ID',
  `favorite_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '收藏类型',
  `favorite_id` int NOT NULL COMMENT '被收藏对象ID',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '收藏时间',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `uk_user_favorite`(`user_id`, `favorite_type`, `favorite_id`) USING BTREE,
  CONSTRAINT `favorites_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '收藏表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of favorites
-- ----------------------------
INSERT INTO `favorites` VALUES (6, 4, 'hotel', 1, '2026-05-01 19:18:51');
INSERT INTO `favorites` VALUES (7, 4, 'tour_group', 2, '2026-05-01 19:18:51');
INSERT INTO `favorites` VALUES (8, 5, 'hotel', 4, '2026-05-01 19:18:51');
INSERT INTO `favorites` VALUES (9, 6, 'tour_group', 1, '2026-05-01 19:18:51');
INSERT INTO `favorites` VALUES (10, 6, 'hotel', 2, '2026-05-01 19:18:51');

-- ----------------------------
-- Table structure for hotels
-- ----------------------------
DROP TABLE IF EXISTS `hotels`;
CREATE TABLE `hotels`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '酒店唯一标识',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '酒店名称',
  `address` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '酒店地址',
  `city` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '所在城市',
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT '联系电话',
  `price_per_night` decimal(10, 2) NOT NULL COMMENT '每晚价格',
  `rating` decimal(3, 1) NULL DEFAULT 0.0 COMMENT '评分(0-5)',
  `elderly_friendly` tinyint(1) NULL DEFAULT 1 COMMENT '是否老年友好',
  `facilities` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '设施描述(JSON)',
  `images` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '图片URL列表(JSON)',
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '酒店描述',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_hotels_city`(`city`) USING BTREE,
  INDEX `idx_hotels_elderly_friendly`(`elderly_friendly`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 6 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '酒店表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of hotels
-- ----------------------------
INSERT INTO `hotels` VALUES (6, '松鹤楼养老酒店', '上海市浦东新区芳甸路300号', '上海', '021-68888888', 688.00, 4.8, 1, '无障碍通道,电梯,医护站,营养餐厅', 'https://example.com/hotel1.jpg', '专为老年人设计的舒适酒店，配备专业护理人员。', '2026-05-01 19:08:46', '2026-05-01 19:08:46');
INSERT INTO `hotels` VALUES (7, '颐和康养中心', '北京市朝阳区北苑路58号', '北京', '010-84888888', 888.00, 4.9, 1, '智能呼叫系统,康复理疗室,花园散步道', 'https://example.com/hotel2.jpg', '五星级康养服务，提供个性化健康管理。', '2026-05-01 19:08:46', '2026-05-01 19:08:46');
INSERT INTO `hotels` VALUES (8, '江南水乡民宿', '苏州市姑苏区平江路25号', '苏州', '0512-67888888', 398.00, 4.5, 0, '临河观景,免费茶室', 'https://example.com/hotel3.jpg', '适合喜欢安静的老人，但需上下楼梯。', '2026-05-01 19:08:46', '2026-05-01 19:08:46');
INSERT INTO `hotels` VALUES (9, '海滨疗养酒店', '三亚市海棠湾北路1号', '三亚', '0898-88668888', 1280.00, 4.9, 1, '私人沙滩,医疗中心,恒温泳池', 'https://example.com/hotel4.jpg', '冬季候鸟老人首选。', '2026-05-01 19:08:46', '2026-05-01 19:08:46');

-- ----------------------------
-- Table structure for messages
-- ----------------------------
DROP TABLE IF EXISTS `messages`;
CREATE TABLE `messages`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `sender_id` int NULL DEFAULT NULL,
  `receiver_id` int NULL DEFAULT NULL,
  `is_broadcast` tinyint(1) NULL DEFAULT 0,
  `is_read` tinyint(1) NULL DEFAULT 0,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `sender_id`(`sender_id`) USING BTREE,
  INDEX `receiver_id`(`receiver_id`) USING BTREE,
  INDEX `idx_messages_is_broadcast`(`is_broadcast`) USING BTREE,
  INDEX `idx_messages_is_read`(`is_read`) USING BTREE,
  CONSTRAINT `messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `admins` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT,
  CONSTRAINT `messages_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of messages
-- ----------------------------
INSERT INTO `messages` VALUES (13, '欢迎使用安心游', '感谢您注册安心游老年旅游平台，祝您旅途愉快！', 1, 4, 0, 1, '2026-05-01 19:21:26');
INSERT INTO `messages` VALUES (14, '新团上线通知', '海南暖冬疗养团已开放报名，欢迎咨询！', 1, NULL, 1, 0, '2026-05-01 19:21:26');
INSERT INTO `messages` VALUES (15, '行程确认提醒', '您报名的北京文化养生游已确认，请准备好身份证。', 1, 5, 0, 0, '2026-05-01 19:21:26');
INSERT INTO `messages` VALUES (16, '健康提示', '近期气温变化大，请老年朋友注意防寒保暖。', 1, NULL, 1, 0, '2026-05-01 19:21:26');

-- ----------------------------
-- Table structure for system_settings
-- ----------------------------
DROP TABLE IF EXISTS `system_settings`;
CREATE TABLE `system_settings`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `setting_key` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `setting_value` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL,
  `description` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `setting_key`(`setting_key`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of system_settings
-- ----------------------------
INSERT INTO `system_settings` VALUES (1, 'site_name', '安心游老年旅游平台', '网站名称', '2026-05-01 19:21:34', '2026-05-01 19:21:34');
INSERT INTO `system_settings` VALUES (2, 'contact_phone', '400-888-8888', '客服电话', '2026-05-01 19:21:34', '2026-05-01 19:21:34');
INSERT INTO `system_settings` VALUES (3, 'elderly_default_walking_distance', '500', '老人默认步行距离（米）', '2026-05-01 19:21:34', '2026-05-01 19:21:34');
INSERT INTO `system_settings` VALUES (4, 'booking_deadline_days', '7', '提前预订天数', '2026-05-01 19:21:34', '2026-05-01 19:21:34');
INSERT INTO `system_settings` VALUES (5, 'version', '1.0.0', '系统版本', '2026-05-01 19:21:34', '2026-05-01 19:21:34');

-- ----------------------------
-- Table structure for tour_groups
-- ----------------------------
DROP TABLE IF EXISTS `tour_groups`;
CREATE TABLE `tour_groups`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '旅游团唯一标识',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '旅游团名称',
  `destination` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '目的地',
  `start_date` date NOT NULL COMMENT '出发日期',
  `duration` int NOT NULL COMMENT '行程天数',
  `price` decimal(10, 2) NOT NULL COMMENT '价格',
  `max_capacity` int NOT NULL COMMENT '最大人数',
  `current_count` int NULL DEFAULT 0 COMMENT '当前报名人数',
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '旅游团描述',
  `itinerary` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '行程安排(JSON)',
  `images` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '图片URL列表(JSON)',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT 'active' COMMENT '状态',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_tour_groups_destination`(`destination`) USING BTREE,
  INDEX `idx_tour_groups_start_date`(`start_date`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '旅游团表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tour_groups
-- ----------------------------
INSERT INTO `tour_groups` VALUES (1, '海南暖冬疗养团', '三亚', '2025-12-10', 7, 3999.00, 20, 3, '为老年人定制的慢节奏疗养之旅', 'Day1:接机...', '[\"https://example.com/tour1.jpg\"]', 'active', '2026-05-01 19:17:13', '2026-05-01 19:17:13');
INSERT INTO `tour_groups` VALUES (2, '北京文化养生游', '北京', '2025-11-05', 5, 2899.00, 15, 2, '故宫、颐和园，入住康养酒店', 'Day1:故宫...', '[\"https://example.com/tour2.jpg\"]', 'active', '2026-05-01 19:17:13', '2026-05-01 19:17:13');
INSERT INTO `tour_groups` VALUES (3, '苏州园林休闲团', '苏州', '2025-10-20', 4, 1899.00, 10, 1, '慢游园林，品苏式早茶', 'Day1:拙政园...', '[\"https://example.com/tour3.jpg\"]', 'finished', '2026-05-01 19:17:13', '2026-05-01 19:17:13');

-- ----------------------------
-- Table structure for trips
-- ----------------------------
DROP TABLE IF EXISTS `trips`;
CREATE TABLE `trips`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '行程唯一标识',
  `user_id` int NOT NULL COMMENT '关联用户ID',
  `origin` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '出发地',
  `destination` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '目的地',
  `start_date` date NOT NULL COMMENT '出发日期',
  `end_date` date NOT NULL COMMENT '返回日期',
  `route_details` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT '路线详情(JSON)',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT 'pending' COMMENT '状态',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  INDEX `idx_trips_status`(`status`) USING BTREE,
  INDEX `idx_trips_start_date`(`start_date`) USING BTREE,
  CONSTRAINT `trips_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '行程表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of trips
-- ----------------------------
INSERT INTO `trips` VALUES (4, 4, '北京', '上海', '2025-11-01', '2025-11-05', '北京南站-高铁-上海虹桥，入住松鹤楼酒店', 'planned', '2026-05-01 19:18:23', '2026-05-01 19:18:23');
INSERT INTO `trips` VALUES (5, 5, '杭州', '苏州', '2025-10-25', '2025-10-28', '自驾，途中游览周庄', 'ongoing', '2026-05-01 19:18:23', '2026-05-01 19:18:23');
INSERT INTO `trips` VALUES (6, 6, '广州', '三亚', '2025-12-20', '2025-12-27', '飞机直飞三亚，参加旅行团', 'planning', '2026-05-01 19:18:23', '2026-05-01 19:18:23');

-- ----------------------------
-- Table structure for user_tour_signups
-- ----------------------------
DROP TABLE IF EXISTS `user_tour_signups`;
CREATE TABLE `user_tour_signups`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '报名记录唯一标识',
  `user_id` int NOT NULL COMMENT '关联用户ID',
  `tour_group_id` int NOT NULL COMMENT '关联旅游团ID',
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT 'pending' COMMENT '报名状态',
  `sign_up_time` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '报名时间',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `uk_user_tour`(`user_id`, `tour_group_id`) USING BTREE,
  INDEX `tour_group_id`(`tour_group_id`) USING BTREE,
  CONSTRAINT `user_tour_signups_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT,
  CONSTRAINT `user_tour_signups_ibfk_2` FOREIGN KEY (`tour_group_id`) REFERENCES `tour_groups` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '用户旅游团报名表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of user_tour_signups
-- ----------------------------
INSERT INTO `user_tour_signups` VALUES (21, 4, 1, 'confirmed', '2025-05-01 09:30:00');
INSERT INTO `user_tour_signups` VALUES (22, 5, 2, 'pending', '2025-05-02 14:15:00');
INSERT INTO `user_tour_signups` VALUES (23, 6, 1, 'cancelled', '2025-05-03 11:00:00');
INSERT INTO `user_tour_signups` VALUES (24, 4, 3, 'confirmed', '2025-05-04 10:00:00');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` int NOT NULL AUTO_INCREMENT COMMENT '用户唯一标识',
  `openid` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '微信小程序OpenID',
  `nickname` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT '用户昵称',
  `avatar_url` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT '用户头像URL',
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT '用户手机号',
  `age` int NULL DEFAULT NULL COMMENT '用户年龄',
  `health_status` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT '健康状态描述',
  `walking_distance` int NULL DEFAULT 500 COMMENT '偏好步行距离(米)',
  `rest_frequency` int NULL DEFAULT 30 COMMENT '偏好休息频率(分钟)',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `openid`(`openid`) USING BTREE,
  UNIQUE INDEX `phone`(`phone`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '用户表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (4, 'oABC123def456', '张爷爷', 'https://example.com/avatar1.jpg', '13812345678', 72, '高血压', 3000, 1, '2026-05-01 19:12:16', '2026-05-01 19:12:16');
INSERT INTO `users` VALUES (5, 'oDEF789ghi012', '李奶奶', 'https://example.com/avatar2.jpg', '13987654321', 68, '良好', 5000, 2, '2026-05-01 19:12:16', '2026-05-01 19:12:16');
INSERT INTO `users` VALUES (6, 'oGHI345jk1678', '王叔叔', 'https://example.com/avatar3.jpg', '13711223344', 58, '糖尿病', 2500, 3, '2026-05-01 19:12:16', '2026-05-01 19:12:16');

SET FOREIGN_KEY_CHECKS = 1;

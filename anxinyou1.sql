/*
 Navicat Premium Data Transfer

 Source Server         : anxinyou
 Source Server Type    : MySQL
 Source Server Version : 80300
 Source Host           : localhost:3306
 Source Schema         : anxinyou1

 Target Server Type    : MySQL
 Target Server Version : 80300
 File Encoding         : 65001

 Date: 03/05/2026 17:19:24
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for admins
-- ----------------------------
DROP TABLE IF EXISTS `admins`;
CREATE TABLE `admins`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password_hash` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `role` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT 'admin',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '管理员表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of admins
-- ----------------------------
INSERT INTO `admins` VALUES (1, 'admin', 'root', '系统管理员', '110', 'super_admin', '2026-05-03 17:18:22', '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for emergency_contacts
-- ----------------------------
DROP TABLE IF EXISTS `emergency_contacts`;
CREATE TABLE `emergency_contacts`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `relationship` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `is_default` tinyint(1) NULL DEFAULT 0,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  CONSTRAINT `emergency_contacts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 17 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '紧急联系人表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of emergency_contacts (仅保留王叔叔的紧急联系人)
-- ----------------------------
INSERT INTO `emergency_contacts` VALUES (16, 6, '王磊', '13711223345', '儿子', 1, '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for favorites
-- ----------------------------
DROP TABLE IF EXISTS `favorites`;
CREATE TABLE `favorites`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `favorite_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `favorite_id` int NOT NULL,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `uk_user_favorite`(`user_id`, `favorite_type`, `favorite_id`) USING BTREE,
  CONSTRAINT `favorites_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 13 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '收藏表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of favorites (仅保留王叔叔的收藏)
-- ----------------------------
INSERT INTO `favorites` VALUES (11, 6, 'tour_group', 1, '2026-05-03 17:18:22');
INSERT INTO `favorites` VALUES (12, 6, 'hotel', 7, '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for homestays
-- ----------------------------
DROP TABLE IF EXISTS `homestays`;
CREATE TABLE `homestays`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `city` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `address` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `price_per_night` decimal(10, 2) NOT NULL,
  `rating` decimal(3, 1) NULL DEFAULT 0.0,
  `elderly_friendly` tinyint(1) NULL DEFAULT 1,
  `distance` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `host` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `feature` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `facilities` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_homestays_city`(`city`) USING BTREE,
  INDEX `idx_homestays_elderly_friendly`(`elderly_friendly`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 107 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '民宿表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of homestays
-- ----------------------------
INSERT INTO `homestays` VALUES (101, '田园牧歌民宿', '北京', '北京市郊区田园路88号', '13800138001', 158.00, 4.9, 1, '乡村田园', '张阿姨', '农家饭菜', '菜园采摘,农家厨房,庭院休息', '位于北京郊区，空气清新，提供地道农家饭菜。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `homestays` VALUES (102, '山水人家民宿', '北京', '北京市怀柔区山水路168号', '13800138002', 168.00, 4.8, 1, '依山傍水', '李叔叔', '山景房', '山景阳台,观景露台,免费停车', '依山傍水，风景秀丽，适合休闲度假。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `homestays` VALUES (103, '四合院民宿', '北京', '北京市东城区胡同深处', '13800138003', 198.00, 4.9, 1, '胡同深处', '王奶奶', '老北京风情', '四合院建筑,传统家具,胡同游览', '原汁原味的老北京四合院，感受传统文化。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `homestays` VALUES (104, '温馨小院民宿', '北京', '北京市顺义区温馨路66号', '13800138004', 148.00, 4.7, 1, '郊区安静', '赵阿姨', '菜园采摘', '有机菜园,农家小院,宠物友好', '温馨的农家小院，可以自己采摘新鲜蔬菜。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `homestays` VALUES (105, '香山人家民宿', '北京', '北京市海淀区香山脚下', '13800138005', 188.00, 4.8, 1, '香山脚下', '孙叔叔', '登山便利', '登山向导,休息茶室,观景平台', '位于香山脚下，方便登山锻炼，空气清新。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `homestays` VALUES (106, '运河人家民宿', '北京', '北京市通州区运河边', '13800138006', 155.00, 4.6, 1, '运河边', '周阿姨', '河边散步', '运河观景,垂钓平台,早餐供应', '紧邻运河，可以散步垂钓，悠闲惬意。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for hotels
-- ----------------------------
DROP TABLE IF EXISTS `hotels`;
CREATE TABLE `hotels`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `address` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `city` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `price_per_night` decimal(10, 2) NOT NULL,
  `rating` decimal(3, 1) NULL DEFAULT 0.0,
  `elderly_friendly` tinyint(1) NULL DEFAULT 1,
  `facilities` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `images` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_hotels_city`(`city`) USING BTREE,
  INDEX `idx_hotels_elderly_friendly`(`elderly_friendly`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 10 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '酒店表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of hotels
-- ----------------------------
INSERT INTO `hotels` VALUES (6, '松鹤楼养老酒店', '上海市浦东新区芳甸路300号', '上海', '021-68888888', 688.00, 4.8, 1, '无障碍通道,电梯,医护站,营养餐厅', 'https://example.com/hotel1.jpg', '专为老年人设计的舒适酒店，配备专业护理人员。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `hotels` VALUES (7, '颐和康养中心', '北京市朝阳区北苑路58号', '北京', '010-84888888', 888.00, 4.9, 1, '智能呼叫系统,康复理疗室,花园散步道', 'https://example.com/hotel2.jpg', '五星级康养服务，提供个性化健康管理。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `hotels` VALUES (8, '江南水乡民宿', '苏州市姑苏区平江路25号', '苏州', '0512-67888888', 398.00, 4.5, 0, '临河观景,免费茶室', 'https://example.com/hotel3.jpg', '适合喜欢安静的老人，但需上下楼梯。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `hotels` VALUES (9, '海滨疗养酒店', '三亚市海棠湾北路1号', '三亚', '0898-88668888', 1280.00, 4.9, 1, '私人沙滩,医疗中心,恒温泳池', 'https://example.com/hotel4.jpg', '冬季候鸟老人首选。', '2026-05-03 17:18:22', '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for messages
-- ----------------------------
DROP TABLE IF EXISTS `messages`;
CREATE TABLE `messages`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `content` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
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
) ENGINE = InnoDB AUTO_INCREMENT = 17 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '消息表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of messages (仅保留广播消息)
-- ----------------------------
INSERT INTO `messages` VALUES (14, '新团上线通知', '海南暖冬疗养团已开放报名，欢迎咨询！', 1, NULL, 1, 0, '2026-05-03 17:18:22');
INSERT INTO `messages` VALUES (16, '健康提示', '近期气温变化大，请老年朋友注意防寒保暖。', 1, NULL, 1, 0, '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for system_settings
-- ----------------------------
DROP TABLE IF EXISTS `system_settings`;
CREATE TABLE `system_settings`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `setting_key` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `setting_value` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `description` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `setting_key`(`setting_key`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 6 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '系统设置表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of system_settings
-- ----------------------------
INSERT INTO `system_settings` VALUES (1, 'site_name', '安心游老年旅游平台', '网站名称', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `system_settings` VALUES (2, 'contact_phone', '400-888-8888', '客服电话', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `system_settings` VALUES (3, 'elderly_default_walking_distance', '500', '老人默认步行距离（米）', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `system_settings` VALUES (4, 'booking_deadline_days', '7', '提前预订天数', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `system_settings` VALUES (5, 'version', '1.0.0', '系统版本', '2026-05-03 17:18:22', '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for tour_groups
-- ----------------------------
DROP TABLE IF EXISTS `tour_groups`;
CREATE TABLE `tour_groups`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `destination` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `start_date` date NOT NULL,
  `duration` int NOT NULL,
  `price` decimal(10, 2) NOT NULL,
  `max_capacity` int NOT NULL,
  `current_count` int NULL DEFAULT 0,
  `description` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `itinerary` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `images` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT 'active',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `idx_tour_groups_destination`(`destination`) USING BTREE,
  INDEX `idx_tour_groups_start_date`(`start_date`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '旅游团表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of tour_groups
-- ----------------------------
INSERT INTO `tour_groups` VALUES (1, '海南暖冬疗养团', '三亚', '2025-12-10', 7, 3999.00, 20, 3, '为老年人定制的慢节奏疗养之旅', 'Day1:接机入住酒店，休息调整', 'https://example.com/tour1.jpg', 'active', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `tour_groups` VALUES (2, '北京文化养生游', '北京', '2025-11-05', 5, 2899.00, 15, 2, '故宫、颐和园，入住康养酒店', 'Day1:故宫深度游览', 'https://example.com/tour2.jpg', 'active', '2026-05-03 17:18:22', '2026-05-03 17:18:22');
INSERT INTO `tour_groups` VALUES (3, '苏州园林休闲团', '苏州', '2025-10-20', 4, 1899.00, 10, 1, '慢游园林，品苏式早茶', 'Day1:拙政园、狮子林', 'https://example.com/tour3.jpg', 'finished', '2026-05-03 17:18:22', '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for trips
-- ----------------------------
DROP TABLE IF EXISTS `trips`;
CREATE TABLE `trips`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `origin` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `destination` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `start_date` date NOT NULL,
  `end_date` date NOT NULL,
  `route_details` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL,
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT 'pending',
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `user_id`(`user_id`) USING BTREE,
  INDEX `idx_trips_status`(`status`) USING BTREE,
  INDEX `idx_trips_start_date`(`start_date`) USING BTREE,
  CONSTRAINT `trips_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 7 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '行程表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of trips (仅保留王叔叔的行程)
-- ----------------------------
INSERT INTO `trips` VALUES (6, 6, '广州', '三亚', '2025-12-20', '2025-12-27', '飞机直飞三亚，参加旅行团', 'planning', '2026-05-03 17:18:22', '2026-05-03 17:18:22');

-- ----------------------------
-- Table structure for user_tour_signups
-- ----------------------------
DROP TABLE IF EXISTS `user_tour_signups`;
CREATE TABLE `user_tour_signups`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `tour_group_id` int NOT NULL,
  `status` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT 'pending',
  `sign_up_time` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `uk_user_tour`(`user_id`, `tour_group_id`) USING BTREE,
  INDEX `tour_group_id`(`tour_group_id`) USING BTREE,
  CONSTRAINT `user_tour_signups_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT,
  CONSTRAINT `user_tour_signups_ibfk_2` FOREIGN KEY (`tour_group_id`) REFERENCES `tour_groups` (`id`) ON DELETE CASCADE ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 25 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '用户旅游团报名表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of user_tour_signups (仅保留王叔叔的报名)
-- ----------------------------
INSERT INTO `user_tour_signups` VALUES (23, 6, 1, 'cancelled', '2025-05-03 11:00:00');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `openid` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `nickname` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `avatar_url` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `phone` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `age` int NULL DEFAULT NULL,
  `health_status` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL,
  `walking_distance` int NULL DEFAULT 500,
  `rest_frequency` int NULL DEFAULT 30,
  `created_at` datetime NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `openid`(`openid`) USING BTREE,
  UNIQUE INDEX `phone`(`phone`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 7 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '用户表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users (仅保留王叔叔)
-- ----------------------------
INSERT INTO `users` VALUES (6, 'oGHI345jk1678', '王叔叔', 'https://example.com/avatar3.jpg', '13711223344', 58, '糖尿病', 2500, 3, '2026-05-03 17:18:22', '2026-05-03 17:18:22');

SET FOREIGN_KEY_CHECKS = 1;

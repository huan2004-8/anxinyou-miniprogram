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

 Date: 01/05/2026 18:08:30
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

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
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = '酒店表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of hotels
-- ----------------------------
INSERT INTO `hotels` VALUES (1, '金色年华康养酒店', '北京市朝阳区建国门外大街1号', '北京', '010-5678 1234', 688.00, 4.8, 1, '轮椅坡道,无障碍电梯,房间扶手,淋浴凳,紧急呼叫系统,大字标识,老花镜提供,24小时医护值班,健康监测', '/images/beijing_golden1.jpg,/images/beijing_golden2.jpg', '专为老年人设计的康养酒店，所有房间均采用适老化设计，防滑地面，免费提供拐杖和轮椅出租，并有专业的康养顾问服务。距离朝阳医院仅500米。', '2025-01-10 10:00:00', '2025-01-10 10:00:00');
INSERT INTO `hotels` VALUES (2, '颐和安养居', '上海市浦东新区锦绣路300号', '上海', '021-6889 8888', 799.00, 4.9, 1, '智能紧急呼叫系统,防滑浴室,坐式淋浴,夜间照明灯,适老电梯,康复理疗室,定期义诊,助行器具租借', '/images/shanghai_yihe1.jpg,/images/shanghai_yihe2.jpg', '位于上海内环内，提供全方位养老服务，设有健康餐厅和康复中心，为老年人提供定期健康讲座。', '2025-01-12 10:00:00', '2025-01-12 10:00:00');
INSERT INTO `hotels` VALUES (3, '夕阳红温馨之家', '成都市青羊区光华大道二段88号', '成都', '028-8765 4321', 398.00, 4.7, 1, '无障碍通道,老年活动室,医疗服务站,防滑地板,扶手,拐杖存放处,园区求助按铃', '/images/chengdu_sunset1.jpg', '毗邻浣花溪公园，环境优雅空气清新，开设老年大学课程，提供棋牌活动，膳食个性化。', '2025-01-15 10:00:00', '2025-01-15 10:00:00');
INSERT INTO `hotels` VALUES (4, '长寿桥酒店', '广州市越秀区沿江西路123号', '广州', '020-8333 6666', 520.00, 4.6, 1, '无障碍通道,大字电话,紧急按钮,浴室扶手,防滑垫,助行器借用,老广州文化体验', '/images/guangzhou_longevity1.jpg', '靠近珠江边，酒店提供免费测血压服务，并有接受过老年人服务培训的员工，提供轮椅专用道。', '2025-01-18 10:00:00', '2025-01-18 10:00:00');
INSERT INTO `hotels` VALUES (5, '静心老年公寓', '杭州市西湖区杨公堤29号', '杭州', '0571-8799 1234', 450.00, 4.8, 1, '防滑地板,扶手,紧急呼叫系统,夜灯,远程医疗咨询,适老园艺区,品茶室', '/images/hangzhou_tranquil1.jpg', '西湖景区内，安静舒适，酒店提供免费书法、太极活动，所有服务人员均具备老年人护理常识。', '2025-01-20 10:00:00', '2025-01-20 10:00:00');

SET FOREIGN_KEY_CHECKS = 1;

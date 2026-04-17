/*
 * 初始化数据库脚本 - 完整版
 * 包含所有Django系统表和业务表
 * 使用方法：
 * 1. mysql -u root -p < init_tourist_db.sql
 * 2. python manage.py migrate --fake
 * 3. python manage.py createsuperuser (创建管理员账号)
 * 4. python manage.py runserver
 */

-- 删除已存在的数据库（如果存在）
DROP DATABASE IF EXISTS tourist_booking_db;

-- 创建新数据库
CREATE DATABASE tourist_booking_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE tourist_booking_db;

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ===========================
-- Django 系统表
-- ===========================

-- 1. django_migrations (迁移记录表)
DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. django_content_type (内容类型表)
DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`, `model`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 插入基础 content types
INSERT INTO `django_content_type` (`app_label`, `model`) VALUES
('admin', 'logentry'),
('auth', 'permission'),
('auth', 'group'),
('auth', 'user'),
('contenttypes', 'contenttype'),
('sessions', 'session'),
('attractions', 'attraction'),
('attractions', 'category'),
('bookings', 'booking'),
('reviews', 'review'),
('search', 'searchhistory'),
('accounts', 'userprofile'),
('bookings', 'bookingcancellation'),
('reviews', 'reviewreply'),
('search', 'popularsearch'),
('search', 'searchsuggestion');

-- 3. django_session (会话表)
DROP TABLE IF EXISTS `django_session`;
CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. auth_permission (权限表)
DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`, `codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 插入基础权限 (每个模型的4个基础权限: add, change, delete, view)
INSERT INTO `auth_permission` (`name`, `content_type_id`, `codename`) VALUES
('Can add log entry', 1, 'add_logentry'),
('Can change log entry', 1, 'change_logentry'),
('Can delete log entry', 1, 'delete_logentry'),
('Can view log entry', 1, 'view_logentry'),
('Can add permission', 2, 'add_permission'),
('Can change permission', 2, 'change_permission'),
('Can delete permission', 2, 'delete_permission'),
('Can view permission', 2, 'view_permission'),
('Can add group', 3, 'add_group'),
('Can change group', 3, 'change_group'),
('Can delete group', 3, 'delete_group'),
('Can view group', 3, 'view_group'),
('Can add user', 4, 'add_user'),
('Can change user', 4, 'change_user'),
('Can delete user', 4, 'delete_user'),
('Can view user', 4, 'view_user'),
('Can add content type', 5, 'add_contenttype'),
('Can change content type', 5, 'change_contenttype'),
('Can delete content type', 5, 'delete_contenttype'),
('Can view content type', 5, 'view_contenttype'),
('Can add session', 6, 'add_session'),
('Can change session', 6, 'change_session'),
('Can delete session', 6, 'delete_session'),
('Can view session', 6, 'view_session'),
('Can add attraction', 7, 'add_attraction'),
('Can change attraction', 7, 'change_attraction'),
('Can delete attraction', 7, 'delete_attraction'),
('Can view attraction', 7, 'view_attraction'),
('Can add category', 8, 'add_category'),
('Can change category', 8, 'change_category'),
('Can delete category', 8, 'delete_category'),
('Can view category', 8, 'view_category'),
('Can add booking', 9, 'add_booking'),
('Can change booking', 9, 'change_booking'),
('Can delete booking', 9, 'delete_booking'),
('Can view booking', 9, 'view_booking'),
('Can add review', 10, 'add_review'),
('Can change review', 10, 'change_review'),
('Can delete review', 10, 'delete_review'),
('Can view review', 10, 'view_review'),
('Can add search history', 11, 'add_searchhistory'),
('Can change search history', 11, 'change_searchhistory'),
('Can delete search history', 11, 'delete_searchhistory'),
('Can view search history', 11, 'view_searchhistory'),
('Can add user profile', 12, 'add_userprofile'),
('Can change user profile', 12, 'change_userprofile'),
('Can delete user profile', 12, 'delete_userprofile'),
('Can view user profile', 12, 'view_userprofile'),
('Can add booking cancellation', 13, 'add_bookingcancellation'),
('Can change booking cancellation', 13, 'change_bookingcancellation'),
('Can delete booking cancellation', 13, 'delete_bookingcancellation'),
('Can view booking cancellation', 13, 'view_bookingcancellation'),
('Can add review reply', 14, 'add_reviewreply'),
('Can change review reply', 14, 'change_reviewreply'),
('Can delete review reply', 14, 'delete_reviewreply'),
('Can view review reply', 14, 'view_reviewreply'),
('Can add popular search', 15, 'add_popularsearch'),
('Can change popular search', 15, 'change_popularsearch'),
('Can delete popular search', 15, 'delete_popularsearch'),
('Can view popular search', 15, 'view_popularsearch'),
('Can add search suggestion', 16, 'add_searchsuggestion'),
('Can change search suggestion', 16, 'change_searchsuggestion'),
('Can delete search suggestion', 16, 'delete_searchsuggestion'),
('Can view search suggestion', 16, 'view_searchsuggestion');

-- 5. auth_group (组表)
DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. auth_group_permissions (组权限关联表)
DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`, `permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_group_permissions_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 7. auth_user_groups (用户组关联表)
DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`, `group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` (`user_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 8. auth_user_user_permissions (用户权限关联表)
DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`, `permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` (`user_id`),
  KEY `auth_user_user_permissions_permissio_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `auth_user_user_permissions_permissio_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 9. django_admin_log (管理日志表)
DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ===========================
-- 业务表
-- ===========================

-- 10. auth_user (用户表)
DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 11. attractions_category (景点分类表)
DROP TABLE IF EXISTS `accounts_userprofile`;
CREATE TABLE `accounts_userprofile` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `phone` varchar(15) DEFAULT NULL,
  `avatar` varchar(100) DEFAULT NULL,
  `birth_date` date DEFAULT NULL,
  `gender` varchar(10) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `accounts_userprofile_user_id_key` (`user_id`),
  CONSTRAINT `accounts_userprofile_user_id_fk` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `attractions_category`;
CREATE TABLE `attractions_category` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `slug` varchar(100) NOT NULL,
  `description` longtext NOT NULL,
  `icon` varchar(100) DEFAULT NULL,
  `created_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`),
  UNIQUE KEY `slug` (`slug`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 12. attractions_attraction (景点信息表)
DROP TABLE IF EXISTS `attractions_attraction`;
CREATE TABLE `attractions_attraction` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(200) NOT NULL,
  `slug` varchar(200) NOT NULL,
  `description` longtext NOT NULL,
  `location` varchar(300) NOT NULL,
  `latitude` decimal(9,6) DEFAULT NULL,
  `longitude` decimal(9,6) DEFAULT NULL,
  `adult_price` decimal(8,2) DEFAULT NULL,
  `child_price` decimal(8,2) DEFAULT NULL,
  `student_price` decimal(8,2) DEFAULT NULL,
  `min_price` decimal(8,2) NOT NULL DEFAULT 50.00,
  `rating` decimal(3,2) NOT NULL DEFAULT 4.50,
  `view_count` int unsigned NOT NULL DEFAULT 0,
  `max_capacity` int unsigned NOT NULL,
  `current_bookings` int unsigned NOT NULL DEFAULT 0,
  `opening_hours` longtext NOT NULL,
  `contact_phone` varchar(20) DEFAULT NULL,
  `contact_email` varchar(254) DEFAULT NULL,
  `service_hours` varchar(50) NOT NULL DEFAULT '09:00-18:00',
  `image` varchar(100) NOT NULL DEFAULT '',
  `is_active` tinyint(1) NOT NULL DEFAULT 1,
  `is_featured` tinyint(1) NOT NULL DEFAULT 0,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `category_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `slug` (`slug`),
  KEY `attractions_attraction_category_id_fk` (`category_id`),
  CONSTRAINT `attractions_attraction_category_id_fk` FOREIGN KEY (`category_id`) REFERENCES `attractions_category` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 13. bookings_booking (预约表)
DROP TABLE IF EXISTS `bookings_booking`;
CREATE TABLE `bookings_booking` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `visit_date` date NOT NULL,
  `adult_count` int unsigned NOT NULL DEFAULT 0,
  `child_count` int unsigned NOT NULL DEFAULT 0,
  `student_count` int unsigned NOT NULL DEFAULT 0,
  `total_price` decimal(10,2) NOT NULL,
  `status` varchar(20) NOT NULL,
  `payment_status` varchar(20) NOT NULL DEFAULT 'unpaid',
  `paid_at` datetime(6) DEFAULT NULL,
  `refunded_at` datetime(6) DEFAULT NULL,
  `active_marker` smallint unsigned DEFAULT 1,
  `contact_phone` varchar(15) NOT NULL,
  `contact_email` varchar(254) NOT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `confirmed_at` datetime(6) DEFAULT NULL,
  `attraction_id` bigint NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uniq_booking_user_attraction_date_active_marker` (`user_id`, `attraction_id`, `visit_date`, `active_marker`),
  KEY `bookings_booking_attraction_id_fk` (`attraction_id`),
  KEY `bookings_booking_user_id_fk` (`user_id`),
  CONSTRAINT `bookings_booking_attraction_id_fk` FOREIGN KEY (`attraction_id`) REFERENCES `attractions_attraction` (`id`),
  CONSTRAINT `bookings_booking_user_id_fk` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 14. reviews_review (评价表)
DROP TABLE IF EXISTS `bookings_bookingcancellation`;
CREATE TABLE `bookings_bookingcancellation` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `reason` longtext NOT NULL,
  `cancelled_at` datetime(6) NOT NULL,
  `refund_amount` decimal(10,2) DEFAULT NULL,
  `booking_id` bigint NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `bookings_bookingcancellation_booking_id_key` (`booking_id`),
  CONSTRAINT `bookings_bookingcancellation_booking_id_fk` FOREIGN KEY (`booking_id`) REFERENCES `bookings_booking` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `reviews_review`;
CREATE TABLE `reviews_review` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `rating` int unsigned NOT NULL,
  `content` longtext NOT NULL,
  `visit_date` date DEFAULT NULL,
  `visit_type` varchar(20) NOT NULL,
  `is_approved` tinyint(1) NOT NULL DEFAULT 0,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `attraction_id` bigint NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `reviews_review_user_id_attraction_id_uniq` (`user_id`, `attraction_id`),
  KEY `reviews_review_attraction_id_fk` (`attraction_id`),
  KEY `reviews_review_user_id_fk` (`user_id`),
  CONSTRAINT `reviews_review_attraction_id_fk` FOREIGN KEY (`attraction_id`) REFERENCES `attractions_attraction` (`id`),
  CONSTRAINT `reviews_review_user_id_fk` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 15. search_searchhistory (搜索历史表)
DROP TABLE IF EXISTS `reviews_reviewreply`;
CREATE TABLE `reviews_reviewreply` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `content` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `review_id` bigint NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `reviews_reviewreply_review_id_fk` (`review_id`),
  KEY `reviews_reviewreply_user_id_fk` (`user_id`),
  CONSTRAINT `reviews_reviewreply_review_id_fk` FOREIGN KEY (`review_id`) REFERENCES `reviews_review` (`id`),
  CONSTRAINT `reviews_reviewreply_user_id_fk` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `search_searchhistory`;
CREATE TABLE `search_searchhistory` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `query` varchar(200) NOT NULL,
  `results_count` int unsigned NOT NULL DEFAULT 0,
  `created_at` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `search_searchhistory_user_id_fk` (`user_id`),
  CONSTRAINT `search_searchhistory_user_id_fk` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `search_popularsearch`;
CREATE TABLE `search_popularsearch` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `query` varchar(200) NOT NULL,
  `search_count` int unsigned NOT NULL DEFAULT 0,
  `last_searched` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `search_popularsearch_query_key` (`query`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

DROP TABLE IF EXISTS `search_searchsuggestion`;
CREATE TABLE `search_searchsuggestion` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `query` varchar(200) NOT NULL,
  `category` varchar(50) NOT NULL,
  `priority` int unsigned NOT NULL DEFAULT 0,
  `is_active` tinyint(1) NOT NULL DEFAULT 1,
  `created_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ===========================
-- 初始化数据
-- ===========================

-- 插入景点分类数据
INSERT INTO attractions_category (name, slug, description, created_at) VALUES
('自然风光', 'natural-scenery', '壮丽的自然景观，包括山脉、森林、湖泊、瀑布等', NOW()),
('历史文化', 'historical-culture', '悠久的历史文化遗产，包括古迹、博物馆、文化遗址等', NOW()),
('主题公园', 'theme-park', '现代化主题公园，提供各种娱乐设施和表演', NOW()),
('博物馆', 'museum', '各类博物馆和展览馆，展示历史、艺术、科技等', NOW()),
('古镇古村', 'ancient-town', '保存完好的古镇古村落，体验传统建筑和文化', NOW()),
('宗教文化', 'religious-culture', '寺庙、道观、教堂等宗教文化场所', NOW()),
('海滨度假', 'beach-resort', '美丽的海滨度假胜地，享受阳光沙滩和海洋活动', NOW()),
('森林公园', 'forest-park', '绿色森林氧吧，适合徒步、野餐和自然观察', NOW()),
('科技园区', 'science-park', '现代科技展览和创新体验中心', NOW()),
('民俗风情', 'folk-customs', '体验各地民俗文化和传统节庆活动', NOW()),
('美食街区', 'food-street', '特色美食聚集地，品尝地道地方美食', NOW()),
('体育休闲', 'sports-leisure', '体育运动场馆和休闲活动中心', NOW());

-- 插入景点数据
INSERT INTO attractions_attraction (
    name, slug, description, category_id, location, latitude, longitude,
    adult_price, child_price, student_price, min_price, rating, view_count,
    max_capacity, current_bookings, opening_hours, contact_phone, contact_email,
    service_hours, is_active, is_featured, created_at, updated_at
) VALUES
('黄山风景区', 'huangshan-mountain', '黄山是世界文化与自然双重遗产，以奇松、怪石、云海、温泉、冬雪"五绝"著称于世，拥有"天下第一奇山"之称。', 1, '安徽省黄山市黄山区', 30.1333, 118.1667, 230.00, 115.00, 115.00, 115.00, 4.80, 125890, 30000, 12450, '旺季(3月-11月):06:30-16:30 淡季(12月-2月):07:00-16:00', '0559-5561111', 'huangshan@example.com', '06:00-18:00', 1, 1, NOW(), NOW()),
('九寨沟国家公园', 'jiuzhaigou-valley', '九寨沟以翠湖、叠瀑、彩林、雪峰、藏情、蓝冰"六绝"著称于世，被誉为"童话世界"、"人间仙境"。', 1, '四川省阿坝藏族羌族自治州九寨沟县', 33.2600, 103.9180, 259.00, 130.00, 130.00, 130.00, 4.90, 98765, 41000, 8900, '07:00-18:00（全年开放）', '0837-7739753', 'jiuzhaigou@example.com', '07:00-19:00', 1, 1, NOW(), NOW()),
('张家界国家森林公园', 'zhangjiajie-forest-park', '张家界国家森林公园是中国第一个国家森林公园，以峰称奇、以谷显幽、以林见秀，有"三千奇峰，八百秀水"之美称。', 1, '湖南省张家界市武陵源区', 29.3170, 110.4790, 248.00, 124.00, 124.00, 124.00, 4.70, 87654, 55000, 12300, '07:00-18:00', '0744-5712189', 'zhangjiajie@example.com', '06:30-18:30', 1, 1, NOW(), NOW()),
('泰山风景区', 'taishan-mountain', '泰山是中国五岳之首，世界文化与自然双重遗产，有"五岳独尊"之称。', 1, '山东省泰安市泰山区', 36.2547, 117.1016, 125.00, 62.50, 62.50, 62.50, 4.60, 54321, 60000, 18900, '全年开放 06:00-18:00', '0538-8066606', NULL, '06:00-18:30', 1, 1, NOW(), NOW()),
('华山风景区', 'huashan-mountain', '华山是中国五岳之一，以险峻著称，有"奇险天下第一山"之称。', 1, '陕西省渭南市华阴市', 34.4899, 110.0898, 180.00, 90.00, 90.00, 90.00, 4.70, 45678, 40000, 12300, '07:00-19:00', '0913-4365089', NULL, '06:30-19:30', 1, 1, NOW(), NOW()),
('故宫博物院', 'forbidden-city', '故宫博物院是在明清两代皇宫及其收藏的基础上建立起来的中国综合性博物馆，也是中国最大的古代文化艺术博物馆。', 2, '北京市东城区景山前街4号', 39.9163, 116.3972, 60.00, 20.00, 20.00, 20.00, 4.90, 156789, 80000, 45600, '旺季(4月-10月):08:30-17:00 淡季(11月-3月):08:30-16:30 周一闭馆', '010-85007421', 'dpm@example.com', '08:30-17:00', 1, 1, NOW(), NOW()),
('秦始皇兵马俑博物馆', 'terracotta-army', '秦始皇兵马俑博物馆是世界最大的地下军事博物馆，被誉为"世界第八大奇迹"。', 2, '陕西省西安市临潼区秦陵北路', 34.3840, 109.2785, 120.00, 35.00, 35.00, 35.00, 4.80, 98765, 65000, 23400, '旺季(3月-11月):08:30-17:30 淡季(12月-2月):08:30-17:00', '029-81399001', 'bmy@example.com', '08:00-18:00', 1, 1, NOW(), NOW()),
('颐和园', 'summer-palace', '颐和园是中国清朝时期皇家园林，被誉为"皇家园林博物馆"。', 2, '北京市海淀区新建宫门路19号', 39.9999, 116.2750, 30.00, 15.00, 15.00, 15.00, 4.70, 76543, 100000, 34500, '旺季(4月-10月):06:30-18:00 淡季(11月-3月):07:00-17:00', '010-62881144', 'yhey@example.com', '06:30-18:00', 1, 1, NOW(), NOW()),
('天坛公园', 'temple-of-heaven', '天坛是明清两代皇帝祭祀皇天、祈五谷丰登之场所，是中国古代祭祀建筑的杰作。', 2, '北京市东城区天坛东里甲1号', 39.8822, 116.4066, 15.00, 8.00, 8.00, 8.00, 4.60, 83421, 60000, 23400, '06:00-22:00（大门开放时间）', '010-67028866', 'info@templeofheaven.com', '08:00-17:30', 1, 0, NOW(), NOW()),
('上海迪士尼乐园', 'shanghai-disneyland', '上海迪士尼乐园是中国内地首座迪士尼主题乐园，拥有七大主题园区。', 3, '上海市浦东新区川沙镇黄赵路310号', 31.1434, 121.6578, 399.00, 299.00, 299.00, 299.00, 4.60, 187654, 80000, 56700, '09:00-21:00（时间会根据季节调整）', '400-180-0000', 'shanghai@disney.com', '08:00-22:00', 1, 1, NOW(), NOW()),
('北京环球影城', 'universal-beijing', '北京环球影城是全球第五家、中国第三家环球影城主题公园。', 3, '北京市通州区环球影城大道1号', 39.8340, 116.6887, 418.00, 318.00, 318.00, 318.00, 4.70, 145678, 90000, 42300, '09:00-20:00（时间会根据季节调整）', '400-877-8187', 'beijing@universal.com', '08:30-20:30', 1, 1, NOW(), NOW()),
('广州长隆欢乐世界', 'chimelong-paradise', '广州长隆欢乐世界是大型游乐园，拥有众多国际级游乐设施。', 3, '广东省广州市番禺区大石镇迎宾路长隆旅游度假区内', 23.0004, 113.3308, 250.00, 175.00, 175.00, 175.00, 4.50, 67890, 50000, 23400, '09:30-18:00', '020-39938888', 'info@chimelong.com', '09:00-19:00', 1, 1, NOW(), NOW()),
('中国国家博物馆', 'national-museum', '中国国家博物馆是世界上单体建筑面积最大的博物馆，收藏了130多万件珍贵文物。', 4, '北京市东城区东长安街16号', 39.9042, 116.3976, 0.00, 0.00, 0.00, 0.00, 4.80, 98765, 60000, 54300, '09:00-17:00（16:00停止入场）周一闭馆', '010-65116400', 'info@chnmuseum.cn', '09:00-17:30', 1, 1, NOW(), NOW()),
('上海科技馆', 'shanghai-science-museum', '上海科技馆是上海市重要的科普教育基地和休闲旅游基地。', 4, '上海市浦东新区世纪大道2000号', 31.2231, 121.5465, 60.00, 30.00, 30.00, 30.00, 4.50, 67890, 45000, 23400, '周二至周日:09:00-17:15 周一闭馆', '021-68622000', 'info@sstm.org.cn', '09:00-17:30', 1, 0, NOW(), NOW()),
('乌镇古镇', 'wuzhen-ancient-town', '乌镇是典型的中国江南水乡古镇，有"鱼米之乡、丝绸之府"之称。', 5, '浙江省嘉兴市桐乡市乌镇镇', 30.7429, 120.4882, 150.00, 75.00, 75.00, 75.00, 4.60, 87654, 50000, 28900, '全年开放 东西栅开放时间不同', '0573-88731088', 'info@wuzhen.com.cn', '08:00-22:00', 1, 1, NOW(), NOW()),
('丽江古城', 'lijiang-ancient-town', '丽江古城是纳西族聚集的地方，充满了浓郁的民族文化气息。', 5, '云南省丽江市古城区', 26.8721, 100.2277, 50.00, 25.00, 25.00, 25.00, 4.60, 98765, 45000, 34200, '全年开放', '0888-5121234', 'info@lijiang.com', '全天开放', 1, 1, NOW(), NOW()),
('凤凰古城', 'fenghuang-ancient-town', '凤凰古城被新西兰著名作家路易·艾黎称赞为中国最美丽的小城。', 5, '湖南省湘西土家族苗族自治州凤凰县沱江镇', 27.9481, 109.5988, 148.00, 74.00, 74.00, 74.00, 4.50, 65432, 40000, 18900, '全年开放', '0743-3221059', 'info@fenghuang.com', '08:00-21:00', 1, 0, NOW(), NOW()),
('少林寺', 'shaolin-temple', '少林寺是中国佛教禅宗祖庭和中国功夫的发源地。', 6, '河南省郑州市登封市嵩山五乳峰下', 34.5043, 112.9894, 80.00, 40.00, 40.00, 40.00, 4.60, 78901, 30000, 16700, '07:30-17:30', '0371-62745117', 'info@shaolin.org.cn', '07:00-18:00', 1, 1, NOW(), NOW()),
('峨眉山', 'emei-mountain', '峨眉山是中国四大佛教名山之一，有着深厚的佛教文化底蕴。', 6, '四川省乐山市峨眉山市黄湾镇', 29.5998, 103.3370, 160.00, 80.00, 80.00, 80.00, 4.70, 82345, 35000, 19800, '全年开放 06:00-18:30', '0833-5533355', 'info@emei.com', '06:00-19:00', 1, 1, NOW(), NOW()),
('三亚亚龙湾', 'yalong-bay', '亚龙湾是三亚最美的海滩，享有"天下第一湾"的美誉。', 7, '海南省三亚市吉阳区亚龙湾国家旅游度假区', 18.2066, 109.6838, 0.00, 0.00, 0.00, 0.00, 4.60, 94567, 60000, 31200, '全年开放', '0898-88560000', 'info@yalong.com', '全天开放', 1, 1, NOW(), NOW()),
('厦门鼓浪屿', 'gulangyu-island', '鼓浪屿是厦门著名风景名胜区，素有"海上花园"之称。', 7, '福建省厦门市思明区鼓浪屿', 24.4467, 118.0699, 0.00, 0.00, 0.00, 0.00, 4.50, 87654, 50000, 28900, '全天开放（景点开放时间不同）', '0592-2065172', 'info@gulangyu.com', '全天开放', 1, 1, NOW(), NOW()),
('青岛金沙滩', 'golden-beach', '青岛金沙滩是我国沙质最细、面积最大、风景最美的沙滩之一。', 7, '山东省青岛市黄岛区金沙滩路', 35.9474, 120.1900, 0.00, 0.00, 0.00, 0.00, 4.40, 65432, 40000, 19800, '全年开放', '0532-86701501', 'info@goldenbeach.com', '全天开放', 1, 0, NOW(), NOW()),
('西双版纳热带植物园', 'xishuangbanna-botanical-garden', '中国面积最大、收集物种最丰富的热带植物园。', 8, '云南省西双版纳傣族自治州勐腊县勐仑镇', 21.9324, 101.2537, 80.00, 40.00, 40.00, 40.00, 4.70, 56789, 30000, 13400, '08:00-18:00', '0691-8715291', 'info@xtbg.ac.cn', '08:00-18:30', 1, 1, NOW(), NOW()),
('张家界天门山', 'tianmen-mountain', '天门山是张家界永定区海拔最高的山，因自然奇观天门洞而得名。', 8, '湖南省张家界市永定区官黎坪天门山', 29.0583, 110.4792, 275.00, 140.00, 140.00, 140.00, 4.60, 76543, 25000, 12800, '08:00-18:00（旺季）08:30-17:30（淡季）', '0744-8366666', 'info@tianmen.com', '08:00-18:30', 1, 0, NOW(), NOW()),
('深圳欢乐谷', 'shenzhen-happy-valley', '深圳欢乐谷是集参与性、观赏性、娱乐性、趣味性于一体的中国现代主题乐园。', 9, '广东省深圳市南山区侨城西路1号', 22.5315, 113.9737, 230.00, 120.00, 120.00, 120.00, 4.50, 89456, 50000, 34500, '09:30-22:00', '0755-26930000', 'info@happyvalley.com.cn', '09:00-22:30', 1, 1, NOW(), NOW()),
('中国科学技术馆', 'china-science-technology-museum', '中国科学技术馆是我国唯一的国家级综合性科技馆。', 9, '北京市朝阳区北辰东路5号', 39.9930, 116.3932, 30.00, 15.00, 15.00, 15.00, 4.60, 54321, 40000, 18900, '周二至周日:09:30-17:00 周一闭馆', '010-59041000', 'info@cstm.org.cn', '09:00-17:30', 1, 0, NOW(), NOW()),
('西藏布达拉宫', 'potala-palace', '布达拉宫是世界上海拔最高的古代宫堡建筑群。', 10, '西藏自治区拉萨市城关区北京中路35号', 29.6577, 91.1170, 200.00, 100.00, 100.00, 100.00, 4.90, 112233, 2300, 2100, '09:30-15:00（需要提前预约）', '0891-6834362', 'info@potala.gov.cn', '09:00-16:00', 1, 1, NOW(), NOW()),
('大理古城', 'dali-ancient-town', '大理古城是南诏国和大理国的都城，是云南著名的历史文化名城。', 10, '云南省大理白族自治州大理市', 25.6008, 100.2699, 0.00, 0.00, 0.00, 0.00, 4.30, 67890, 45000, 23400, '全年开放', '0872-2670345', 'info@dali.com', '全天开放', 1, 0, NOW(), NOW()),
('成都锦里古街', 'jinli-ancient-street', '锦里古街是成都著名的步行商业街，充分展现了四川民风民俗的独特魅力。', 11, '四川省成都市武侯区武侯祠大街231号', 30.6455, 104.0475, 0.00, 0.00, 0.00, 0.00, 4.30, 76543, 30000, 23400, '全年开放', '028-85531155', 'info@jinli.com', '全天开放', 1, 0, NOW(), NOW()),
('西安回民街', 'muslim-quarter', '西安回民街是西安著名的美食文化街区，是西安特色小吃最集中的街区。', 11, '陕西省西安市莲湖区北院门街道', 34.2634, 108.9379, 0.00, 0.00, 0.00, 0.00, 4.20, 87654, 35000, 29800, '全年开放', '029-87286891', 'info@muslimquarter.com', '全天开放', 1, 0, NOW(), NOW()),
('武汉户部巷', 'hubu-xiang', '户部巷是武汉著名的小吃街，有"汉味小吃第一巷"的美誉。', 11, '湖北省武汉市武昌区自由路', 30.5463, 114.3055, 0.00, 0.00, 0.00, 0.00, 4.10, 54321, 20000, 12300, '全年开放', '027-88860000', 'info@hubuxiang.com', '全天开放', 1, 0, NOW(), NOW()),
('北京国家体育场（鸟巢）', 'bird-nest', '国家体育场（鸟巢）是2008年北京奥运会的主体育场，现已成为北京的新地标。', 12, '北京市朝阳区国家体育场南路1号', 39.9929, 116.3965, 50.00, 25.00, 25.00, 25.00, 4.40, 67890, 80000, 12300, '09:00-21:00（时间会根据季节和活动调整）', '010-84373080', 'info@bird-nest.com.cn', '09:00-21:30', 1, 1, NOW(), NOW()),
('上海东方明珠广播电视塔', 'oriental-pearl-tower', '东方明珠是上海的标志性文化景观之一，集都市观光、历史陈列、餐饮娱乐等于一体。', 12, '上海市浦东新区世纪大道1号', 31.2397, 121.4998, 220.00, 110.00, 110.00, 110.00, 4.30, 91234, 5000, 2800, '08:00-21:30', '021-58791888', 'info@orientalpearl.com.cn', '08:00-22:00', 1, 1, NOW(), NOW()),
('成都欢乐谷', 'chengdu-happy-valley', '成都欢乐谷是西部地区规模最大、最具生态特色、最具时尚魅力的现代主题乐园。', 12, '四川省成都市金牛区西华大道16号', 30.6981, 104.0464, 200.00, 120.00, 120.00, 120.00, 4.40, 54321, 35000, 16700, '09:30-20:00', '028-61898188', 'info@chengduhappyvalley.com', '09:00-21:00', 1, 0, NOW(), NOW());

-- Add migration records so the target database matches the current local migration state.
INSERT INTO `django_migrations` (`app`, `name`, `applied`) VALUES
('contenttypes', '0001_initial', '2026-03-22 15:21:00.319513'),
('auth', '0001_initial', '2026-03-22 15:21:00.326517'),
('accounts', '0001_initial', '2026-03-22 15:21:00.337512'),
('admin', '0001_initial', '2026-03-22 15:21:00.344512'),
('admin', '0002_logentry_remove_auto_add', '2026-03-22 15:21:00.351512'),
('admin', '0003_logentry_add_action_flag_choices', '2026-03-22 15:21:00.359106'),
('attractions', '0001_initial', '2026-03-22 15:21:00.366106'),
('attractions', '0002_attraction_min_price_attraction_rating_and_more', '2026-03-22 15:21:00.373107'),
('attractions', '0003_attraction_contact_email_attraction_contact_phone_and_more', '2026-03-22 15:21:00.380110'),
('attractions', '0004_add_categories_and_attractions', '2026-03-22 15:21:00.387110'),
('attractions', '0005_add_categories_and_attractions_safe', '2026-03-22 15:21:00.397620'),
('contenttypes', '0002_remove_content_type_name', '2026-03-22 15:21:00.405218'),
('auth', '0002_alter_permission_name_max_length', '2026-03-22 15:21:00.413217'),
('auth', '0003_alter_user_email_max_length', '2026-03-22 15:21:00.422218'),
('auth', '0004_alter_user_username_opts', '2026-03-22 15:21:00.430218'),
('auth', '0005_alter_user_last_login_null', '2026-03-22 15:21:00.437220'),
('auth', '0006_require_contenttypes_0002', '2026-03-22 15:21:00.444218'),
('auth', '0007_alter_validators_add_error_messages', '2026-03-22 15:21:00.451920'),
('auth', '0008_alter_user_username_max_length', '2026-03-22 15:21:00.458920'),
('auth', '0009_alter_user_last_name_max_length', '2026-03-22 15:21:00.467919'),
('auth', '0010_alter_group_name_max_length', '2026-03-22 15:21:00.473919'),
('auth', '0011_update_proxy_permissions', '2026-03-22 15:21:00.480925'),
('auth', '0012_alter_user_first_name_max_length', '2026-03-22 15:21:00.489924'),
('bookings', '0001_initial', '2026-03-22 15:21:00.496434'),
('bookings', '0002_remove_booking_number_of_visitors_and_more', '2026-03-22 15:21:00.503434'),
('bookings', '0003_booking_unique_constraint', '2026-03-22 15:21:00.510435'),
('bookings', '0004_booking_payment_fields', '2026-03-22 15:21:00.517434'),
('reviews', '0001_initial', '2026-03-22 15:21:00.524433'),
('reviews', '0002_remove_review_images_remove_review_is_recommended_and_more', '2026-03-22 15:21:00.533435'),
('search', '0001_initial', '2026-03-22 15:21:00.540436'),
('sessions', '0001_initial', '2026-03-22 15:21:00.548435');

-- Add the current local login account so the target database matches the source state.
INSERT INTO `auth_user`
(`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`)
VALUES
(1, 'pbkdf2_sha256$1000000$JwpeWzWj3y1ItWr5HY3Uo7$7GWREElds7gS4BNLo0izFjhLtqQGmDQRLKyhpB1WVok=', '2026-03-22 15:24:05.879547', 0, 'syh', '', '', 'xiahua236@gmail.com', 0, 1, '2026-03-22 15:24:03.882276');

-- Add the current local booking record so the target database matches the source state.
INSERT INTO `bookings_booking`
(`id`, `visit_date`, `adult_count`, `child_count`, `student_count`, `total_price`, `status`, `payment_status`, `paid_at`, `refunded_at`, `active_marker`, `contact_phone`, `contact_email`, `notes`, `created_at`, `updated_at`, `confirmed_at`, `attraction_id`, `user_id`)
VALUES
(1, '2026-03-28', 1, 20, 20, 860.00, 'confirmed', 'paid', '2026-03-23 13:01:55.687857', NULL, 1, '13328442979', 'xiahua236@gmail.com', '', '2026-03-23 13:01:54.525386', '2026-03-23 13:01:55.688857', '2026-03-23 13:01:55.687857', 6, 1);

SET FOREIGN_KEY_CHECKS = 1;

-- 初始化完成！
-- 后续步骤：
-- 1. python manage.py migrate --fake
-- 2. python manage.py createsuperuser
-- 3. python manage.py runserver

# 安心游 —— 老年人智能旅游微信小程序

> 专为老年人打造的便捷、安全出行服务平台。

<p align="center">
  <img src="https://img.shields.io/badge/微信小程%E5%BA%8F-native-blue" alt="WeChat Mini Program">
  <img src="https://img.shields.io/badge/后端-Python%20Flask-green" alt="Python Flask">
  <img src="https://img.shields.io/badge/数据库-MySQL%208.x-orange" alt="MySQL">
  <img src="https://img.shields.io/badge/语言-JavaScript%20%E2%80%A2%20Python-lightgrey" alt="Languages">
</p>

## 📖 项目简介

**安心游** 是一款面向老年群体的微信小程序，提供智能行程规划、老年友好住宿推荐、旅游团报名、紧急呼救、旅游安全指南等核心功能。系统采用"微信小程序 + Flask 后端 + MySQL 数据库"的三端架构，支持用户端与管理端双向联动。

### 目标用户
- 50 岁 + 的老年旅行者及其家属
- 关注出行安全的银发族群体

### 核心角色
| 角色 | 平台 | 能力 |
|------|------|------|
| 普通用户 | 微信小程序 | 浏览、预订、收藏、紧急呼救 |
| 管理员 | Web 管理后台 | 用户/酒店/旅游团/消息管理 |

## ✨ 功能特性

### 用户端（微信小程序）

| 功能模块 | 说明 |
|----------|------|
| 🔐 用户认证 | 微信 OpenID 登录 + JWT 令牌，支持测试账号快捷登录 |
| 👤 个人中心 | 编辑资料（年龄、健康状况、步行距离偏好、休息频率偏好） |
| 🏨 住宿推荐 | 酒店 / 民宿双 Tab，支持老年友好筛选、排序、收藏 |
| 🚌 旅游团 | 浏览旅游团列表，查看详细行程，一键报名 |
| 🗺️ 我的旅程 | 查看待出行 / 已计划 / 已完成行程卡片 |
| ❤️ 收藏夹 | 统一管理收藏的酒店、民宿、旅游团 |
| 🆘 紧急呼救 | 一键呼叫预设的紧急联系人 |
| 📋 安全指南 | 6 大类旅游安全知识（行前准备、交通、住宿、应急、健康、限制） |
| 💬 消息通知 | 接收管理员发布的系统公告和活动优惠 |
| 📞 紧急联系人 | 管理多个紧急联系人，设置默认联系人 |
| 🧠 智能行程规划 | （开发中）根据目的地、日期、健康状态自动生成推荐路线 |

### 管理端（Web）

| 功能模块 | 说明 |
|----------|------|
| 👥 用户管理 | 查看、新增、编辑、删除用户信息 |
| 🏨 酒店管理 | 管理酒店 / 民宿列表及详情 |
| 🚌 旅游团管理 | 管理旅游团信息、报名人数 |
| 📢 消息推送 | 向全体用户或指定用户发送广播消息 |
| ⚙️ 系统设置 | 维护小程序基础配置（站点名称、联系方式等） |

## 🛠️ 技术栈

### 前端（微信小程序）
- **框架**: 微信小程序原生开发（WXML + WXSS + JavaScript）
- **UI 规范**: 自定义 TabBar，大字体、高对比度配色（#2EB89B），适配老年用户操作习惯

### 后端（Python Flask）
| 包 | 版本 | 用途 |
|----|------|------|
| Flask | 3.0.0 | Web 框架 |
| Flask-SQLAlchemy | 3.1.1 | ORM |
| Flask-Migrate | 4.0.5 | 数据库迁移 |
| Flask-Cors | 4.0.0 | 跨域支持 |
| PyJWT | 2.8.0 | JWT 认证 |
| PyMySQL | 1.1.0 | MySQL 驱动 |
| cryptography | 41.0.7 | 数据加密 |

### 数据库
- **MySQL 8.x**，11 张表，主外键清晰，支持级联删除和多表关联查询

## 📁 项目结构

```
安心游/
├── pages/                    # 小程序页面
│   ├── home/                 # 首页（紧急呼救、智能行程、推荐旅游团）
│   ├── accommodation/        # 住宿（酒店/民宿）
│   ├── hotel-detail/         # 酒店详情
│   ├── tour-group/           # 我的旅程
│   ├── tour-detail/          # 旅游团详情
│   ├── tours/                # 旅游团列表
│   ├── my/                   # 个人中心
│   ├── login/                # 登录
│   ├── edit-profile/         # 编辑资料
│   ├── favorites/            # 收藏夹
│   ├── safety-guide/         # 旅游安全指南
│   ├── smart-trip/           # 智能行程规划（占位）
│   ├── nearby/               # 附近搜索（占位）
│   └── transportation/       # 出行信息（占位）
├── components/               # 公共组件
├── custom-tab-bar/           # 自定义底部导航栏
├── assets/                   # 页面配图资源
├── images/                   # TabBar 图标
├── backend/                  # Flask 后端
│   ├── app.py                # 主应用 & 路由（~1476 行）
│   ├── models.py             # 数据模型（11 个 Model）
│   ├── config.py             # 配置文件
│   └── templates/admin/      # 管理后台模板
├── *.sql                     # 数据库脚本
├── app.json                  # 小程序全局配置
├── project.config.json       # 项目配置（AppID: wx2fe271951e944e56）
└── 功能设计文档.txt           # 详细功能说明
```

## 🗄️ 数据库设计

共 **11 张表**，覆盖用户、住宿、旅游团、行程、收藏、消息等核心业务：

| 序号 | 表名 | 说明 |
|------|------|------|
| 1 | `users` | 用户表（含健康状态、步行距离偏好等老年属性） |
| 2 | `admins` | 管理员表 |
| 3 | `hotels` | 酒店表（老年友好标记、设施、评分） |
| 4 | `homestays` | 民宿表 |
| 5 | `tour_groups` | 旅游团表（行程、容量、价格） |
| 6 | `user_tour_signups` | 旅游团报名表 |
| 7 | `trips` | 用户行程表 |
| 8 | `emergency_contacts` | 紧急联系人表 |
| 9 | `favorites` | 收藏表（支持酒店/旅游团/行程） |
| 10 | `messages` | 消息通知表（广播 / 定向） |
| 11 | `system_settings` | 系统设置表 |

> 详细 ER 关系图和字段定义见 `数据库设计文档.txt`。

## 🚀 快速开始

### 环境要求
- 微信开发者工具（稳定版）
- Python 3.10+
- MySQL 8.x

### 1. 运行小程序前端

1. 打开 **微信开发者工具**
2. 导入本项目目录 `H:/基于 Python + 微信小程序的安心游/`
3. 在 `project.config.json` 中填入你自己的 AppID（当前为 `wx2fe271951e944e56`）
4. 编译运行

### 2. 启动后端服务

```bash
cd backend

# 创建虚拟环境
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 安装依赖
pip install -r requirements.txt

# 配置数据库
# 编辑 config.py 中的数据库连接字符串:
# DATABASE_URI = "mysql+pymysql://root:password@localhost:3306/anxinyou"

# 初始化数据库
cd ..
python init_full_db.py       # 建表 + 填充示例数据

# 启动服务
cd backend
python app.py
# 服务运行在 http://localhost:5000
```

### 3. 数据库导入（备选）

```bash
mysql -u root -p < anxinyou1.sql
```

## 📡 API 接口概览

后端提供完整的 **RESTful API**，主要接口如下：

### 认证
| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/login` | 微信登录（JS Code → OpenID） |
| POST | `/api/login/test` | 测试登录 |
| POST | `/api/users/register` | 注册 |
| POST | `/api/users/login` | 用户名密码登录 |

### 用户
| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/users/profile` | 获取当前用户信息 |
| PUT | `/api/users/<id>` | 更新用户信息 |

### 住宿
| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/hotels` | 酒店列表 |
| GET | `/api/hotels/<id>` | 酒店详情 |

### 旅游团
| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/tour-groups` | 旅游团列表 |
| POST | `/api/tour-groups/join` | 报名旅游团 |

### 收藏 / 消息 / 紧急联系人
| 方法 | 路径 | 说明 |
|------|------|------|
| GET/POST/DELETE | `/api/favorites` | 收藏管理 |
| GET/POST | `/api/messages` | 消息管理 |
| GET/POST/DELETE | `/api/emergency-contacts` | 紧急联系人管理 |
| GET/POST | `/api/trips` | 行程管理 |

### 管理端（需 JWT 认证）
所有 `/admin/*` 接口需携带 `Authorization: Bearer <token>` 头。

## 🎨 UI 设计亮点

- **大字体、大按钮** — 触控区域充足，方便老年人操作
- **高对比度配色** — 主色调 #2EB89B（青绿色），背景 #f5f5f5
- **底部 TabBar 导航** — 四个核心入口一目了然
- **毛玻璃卡片风格** — 住宿、旅游团列表采用半透明卡片设计

## 📊 代码统计

| 类别 | 文件数 | 约行数 |
|------|--------|--------|
| 小程序前端 JS | 15 | ~2,600 |
| 小程序前端 WXML | 18 | ~750 |
| 小程序前端 WXSS | 18 | ~3,000 |
| 后端 Python | 8 | ~1,800 |
| SQL 脚本 | 3 | ~500 |
| **总计** | **94** | **~5,900+** |

## 📝 开发信息

- **学院**: 计算机工程学院 · 软件工程本 2206 班
- **作者**: 王少博、李俊豪
- **项目类型**: 毕业设计 / 课程项目

## 🔮 后续规划

- [ ] 完善智能行程规划算法（基于用户健康数据自动生成路线）
- [ ] 补全占位页面（附近搜索、出行信息）
- [ ] 真实微信 OAuth 登录接入
- [ ] 管理后台 HTML 模板完善
- [ ] 推送通知集成（微信订阅消息）
- [ ] 推荐算法优化（基于用户收藏和历史的个性化推荐）

## 📄 License

本项目为教学/课程项目，仅供学习交流使用。

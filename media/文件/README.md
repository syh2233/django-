# 基于Django的旅游景点预约系统

## 1. 项目简介
本项目是一个基于 **Django 5.2.8** 框架开发的旅游景点预约系统。系统采用 **Django MVT (Model-View-Template)** 架构模式，实现了用户前台浏览预约与管理员后台独立管理的功能分离。

### 1.1 系统架构 (MVT模式)
系统严格遵循Django的MVT设计模式：
*   **Model (模型层)**: 负责与MySQL数据库交互，定义数据结构（如景点、预约、用户）。
*   **View (视图层)**: 处理业务逻辑，接收用户请求，调用Model获取数据，并选择Template进行渲染。
*   **Template (模板层)**: 负责页面展示，使用Django Template Language (DTL) 生成动态HTML。

> **注意**: 本项目目前采用**服务端渲染 (SSR)** 模式。如果需要对接 **Vue.js** 或 **微信小程序**，需要将 View 层改造为返回 JSON 数据（详见 [5. 接口设计与Vue/小程序对接](#5-接口设计与vue小程序对接)）。

---

## 2. 项目结构说明

```text
tourist_booking_system/
├── manage.py                   # Django项目管理脚本
├── tourist_booking_system/     # 项目核心配置
│   ├── settings.py             # 配置文件(数据库、APP注册、静态文件等)
│   └── urls.py                 # 总路由入口
├── accounts/                   # [APP] 用户账户模块
│   ├── models.py               # UserProfile(用户扩展信息)
│   ├── views.py                # 登录(login), 注册(register), 个人中心(profile)
│   └── forms.py                # 用户表单验证逻辑
├── attractions/                # [APP] 景点管理模块
│   ├── models.py               # Attraction(景点), Category(分类)
│   └── views.py                # 列表展示(list), 详情页(detail), 分类筛选
├── bookings/                   # [APP] 预约核心模块
│   ├── models.py               # Booking(预约单), BookingCancellation(取消记录)
│   └── views.py                # 创建预约(create), 预约列表(list), 取消预约(cancel)
├── reviews/                    # [APP] 评价系统模块
│   ├── models.py               # Review(评价), ReviewReply(回复)
│   └── views.py                # 发布评价, 评价管理
├── search/                     # [APP] 搜索模块
│   ├── models.py               # SearchHistory(历史), PopularSearch(热门)
│   └── views.py                # 搜索逻辑, 热门搜索统计
├── admin_dashboard/            # [APP] 独立管理员后台 (非Django自带Admin)
│   ├── views_rest.py           # 后台核心逻辑 (虽然文件名叫rest，实际是MVT视图)
│   │   ├── dashboard()         # 数据看板
│   │   ├── attraction_list()   # 景点管理
│   │   ├── booking_confirm()   # 预约审核
│   │   └── statistics()        # 图表统计接口
│   └── templates/              # 后台专用模板
├── templates/                  # 全局HTML模板文件
├── static/                     # 静态资源 (CSS, JS, Images)
├── media/                      # 用户上传文件 (头像, 景点图)
├── db.sqlite3                  # 开发环境默认数据库
└── requirements.txt            # 项目依赖列表
```

---

## 3. 环境依赖与安装

### 3.1 核心依赖
请确保安装以下Python包 (建议使用虚拟环境):
```text
Django>=5.2.8
Pillow>=10.0.0      # 图片处理
mysqlclient>=2.2.0  # MySQL驱动 (如使用MySQL)
requests>=2.31.0    # 网络请求
```

### 3.2 安装步骤
1.  **克隆项目**:
    ```bash
    git clone <repository_url>
    cd tourist_booking_system
    ```
2.  **创建虚拟环境**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/Mac
    source venv/bin/activate
    ```
3.  **安装依赖**:
    ```bash
    pip install -r requirements.txt
    # 如果没有requirements.txt，请手动安装:
    pip install django pillow mysqlclient requests
    ```
4.  **数据库迁移**:
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```
5.  **创建超级管理员**:
    ```bash
    python manage.py createsuperuser
    ```
6.  **启动服务器**:
    ```bash
    python manage.py runserver
    ```

---

## 4. 数据库详细设计

### 4.1 用户模块 (`accounts`)
**表名: `accounts_userprofile`**
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| `user_id` | OneToOne | 关联Django内置User表 |
| `phone` | Char(15) | 手机号 |
| `avatar` | Image | 用户头像 |
| `gender` | Char(10) | 性别 (male/female/other) |

### 4.2 景点模块 (`attractions`)
**表名: `attractions_attraction`**
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| `name` | Char(200) | 景点名称 |
| `slug` | Slug | URL唯一标识 |
| `category_id` | FK | 关联Category表 |
| `adult_price` | Decimal | 成人票价 |
| `child_price` | Decimal | 儿童票价 |
| `max_capacity` | Integer | 每日最大接待量 |
| `current_bookings` | Integer | 当前已预约数 (自动计算) |
| `rating` | Decimal | 平均评分 (1.0-5.0) |
| `is_active` | Boolean | 上架状态 |

**表名: `attractions_category`**
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| `name` | Char(100) | 分类名 (如: 自然风光, 历史古迹) |

### 4.3 预约模块 (`bookings`)
**表名: `bookings_booking`**
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| `user_id` | FK | 预约用户 |
| `attraction_id` | FK | 预约景点 |
| `visit_date` | Date | 游览日期 |
| `total_price` | Decimal | 订单总金额 |
| `status` | Char | 状态: `pending`(待确认), `confirmed`(已确认), `cancelled`(已取消), `completed`(已完成) |

### 4.4 评价模块 (`reviews`)
**表名: `reviews_review`**
| 字段名 | 类型 | 说明 |
| :--- | :--- | :--- |
| `user_id` | FK | 评价用户 |
| `attraction_id` | FK | 评价景点 |
| `rating` | Integer | 评分 (1-5) |
| `content` | Text | 评价内容 |
| `is_approved` | Boolean | 审核状态 (默认False) |

---

## 5. 接口设计与Vue/小程序对接

当前系统为 **Django Template** 渲染模式。若要对接 **Vue** 或 **小程序**，需将以下视图改造为返回 JSON 数据的 REST API。

### 5.1 接口映射表

| 功能模块 | 业务逻辑 (View Method) | Django现有路由 (URL) | Vue/小程序建议接口名 (API Endpoint) |
| :--- | :--- | :--- | :--- |
| **用户认证** |
| 登录 | `accounts.views.login_view` | `/accounts/login/` | `POST /api/auth/login` |
| 注册 | `accounts.views.register_view` | `/accounts/register/` | `POST /api/auth/register` |
| 个人信息 | `accounts.views.profile` | `/accounts/profile/` | `GET /api/user/profile` |
| **景点浏览** |
| 景点列表 | `attractions.views.attraction_list` | `/attractions/` | `GET /api/attractions/list` |
| 景点详情 | `attractions.views.attraction_detail` | `/attractions/<pk>/` | `GET /api/attractions/detail?id={pk}` |
| 分类筛选 | `attractions.views.attraction_by_category`| `/attractions/category/<slug>/`| `GET /api/attractions/list?category={slug}` |
| **预约业务** |
| 提交预约 | `bookings.views.create_booking` | `/bookings/create/<id>/` | `POST /api/bookings/create` |
| 我的预约 | `bookings.views.booking_list` | `/bookings/` | `GET /api/user/bookings` |
| 取消预约 | `bookings.views.cancel_booking` | `/bookings/<pk>/cancel/` | `POST /api/bookings/cancel` |
| **评价系统** |
| 发表评价 | `reviews.views.create_review` | `/reviews/create/<id>/` | `POST /api/reviews/publish` |
| 评价列表 | (嵌入在景点详情中) | N/A | `GET /api/attractions/{id}/reviews` |
| **搜索** |
| 关键词搜索 | `search.views.search_home` | `/search/` | `GET /api/search?q={keyword}` |

### 5.2 接口改造指南 (示例)

如果需要将"景点列表"改造为Vue可用接口，请修改 `attractions/views.py`：

**原代码 (Template渲染):**
```python
def attraction_list(request):
    attractions = Attraction.objects.all()
    return render(request, 'attractions/list.html', {'attractions': attractions})
```

**改造后 (JSON API):**
```python
from django.http import JsonResponse

def attraction_list_api(request):
    attractions = Attraction.objects.all().values('id', 'name', 'adult_price', 'image')
    return JsonResponse({'code': 200, 'data': list(attractions)})
```

---

## 6. 独立管理后台 (`admin_dashboard`)

本系统包含一个完全独立于Django Admin的后台管理系统，专为运营人员设计。

*   **访问地址**: `/admin_dashboard/`
*   **主要功能**:
    *   **Dashboard**: 查看今日新增用户、今日订单金额、热门景点Top10（图表展示）。
    *   **景点管理**: 上架/下架景点，修改票价，调整每日最大接待量。
    *   **预约审核**: 审核 `pending` 状态的预约单，操作 `confirm` 或 `reject`。
    *   **评价审核**: 只有审核通过 (`is_approved=True`) 的评价才会在前台显示。
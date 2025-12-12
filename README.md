# 基于Django的旅游景点预约系统

## 项目简介

这是一个基于Django框架开发的旅游景点预约系统，为游客提供便捷的在线景点预约服务，同时为景点管理者提供高效的管理工具。

## 系统架构

### 技术栈
- **后端框架**: Django 5.0.2
- **数据库**: SQLite (开发环境) / MySQL (生产环境)
- **前端框架**: Bootstrap 5
- **图标库**: Font Awesome
- **编程语言**: Python 3.11+

### 项目结构

```
tourist_booking_system/
├── manage.py                     # Django管理脚本
├── tourist_booking_system/       # 项目配置目录
│   ├── __init__.py
│   ├── settings.py              # 项目设置
│   ├── urls.py                  # 主URL配置
│   ├── wsgi.py                  # WSGI配置
│   └── asgi.py                  # ASGI配置
├── accounts/                     # 用户管理模块
│   ├── models.py                # 用户模型
│   ├── views.py                 # 用户视图
│   ├── forms.py                 # 用户表单
│   └── urls.py                  # 用户URL配置
├── attractions/                  # 景点管理模块
│   ├── models.py                # 景点模型
│   ├── views.py                 # 景点视图
│   └── urls.py                  # 景点URL配置
├── bookings/                     # 预约管理模块
│   ├── models.py                # 预约模型
│   ├── views.py                 # 预约视图
│   └── urls.py                  # 预约URL配置
├── search/                       # 搜索功能模块
│   ├── models.py                # 搜索模型
│   ├── views.py                 # 搜索视图
│   └── urls.py                  # 搜索URL配置
├── reviews/                      # 评价系统模块
│   ├── models.py                # 评价模型
│   ├── views.py                 # 评价视图
│   └── urls.py                  # 评价URL配置
├── common/                       # 公共模块
│   ├── models.py                # 公共模型
│   ├── views.py                 # 公共视图
│   └── urls.py                  # 公共URL配置
├── templates/                    # 模板文件目录
│   ├── base.html               # 基础模板
│   └── common/                 # 公共模板
├── static/                       # 静态文件目录
│   ├── css/                    # CSS文件
│   ├── js/                     # JavaScript文件
│   └── images/                 # 图片文件
└── media/                        # 媒体文件目录
    ├── avatars/                # 用户头像
    ├── attraction_images/      # 景点图片
    ├── review_images/          # 评价图片
    └── banners/                # 轮播图
```

## 核心功能模块

### 1. 用户管理模块 (accounts)
- **用户注册**: 支持邮箱验证的用户注册系统
- **用户登录**: 安全的用户认证系统
- **个人资料管理**: 用户信息编辑和头像上传
- **权限管理**: 基于Django的用户权限系统

### 2. 景点管理模块 (attractions)
- **景点信息管理**: 景点基本信息的增删改查
- **分类管理**: 景点分类系统的管理
- **价格管理**: 不同票价类型的管理（成人、儿童、学生）
- **容量控制**: 景点容量和预约数量管理

### 3. 预约管理模块 (bookings)
- **在线预约**: 用户在线预约景点门票
- **预约状态管理**: 预约状态的跟踪和更新
- **取消预约**: 预约取消和退款处理
- **预约统计**: 预约数据的统计分析

### 4. 搜索功能模块 (search)
- **多维度搜索**: 按景点名称、地区、类型、价格等搜索
- **智能推荐**: 基于用户行为的推荐系统
- **搜索历史**: 用户搜索历史记录
- **热门搜索**: 热门搜索关键词展示

### 5. 评价系统模块 (reviews)
- **评价发布**: 用户对景点的文字评价和星级评分
- **评价展示**: 景点详情页的评价展示
- **评分统计**: 景点综合评分计算
- **评价管理**: 管理员审核和管理评价内容

### 6. 公共模块 (common)
- **首页展示**: 网站首页和轮播图管理
- **网站设置**: 网站基本信息配置
- **导航菜单**: 网站导航和页面布局

## 数据模型设计

### 核心模型关系图

```
User (自定义用户模型)
├── Booking (预约记录)
│   └── BookingCancellation (取消记录)
├── Review (评价)
│   └── ReviewReply (评价回复)
├── SearchHistory (搜索历史)
└── ...

Attraction (景点)
├── Category (分类)
├── Review (评价)
├── Booking (预约)
└── ...

PopularSearch (热门搜索)
SearchSuggestion (搜索建议)
SiteSettings (网站设置)
Banner (轮播图)
```

## 安装和运行

### 环境要求
- Python 3.11+
- Django 5.0.2
- MySQL (生产环境) 或 SQLite (开发环境)

### 安装步骤

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd tourist_booking_system
   ```

2. **创建虚拟环境**
   ```bash
   python -m venv tourist_booking_env
   # Windows
   tourist_booking_env\Scripts\activate
   # Linux/Mac
   source tourist_booking_env/bin/activate
   ```

3. **安装依赖**
   ```bash
   pip install django mysqlclient pillow python-decouple
   ```

4. **数据库迁移**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **创建超级用户**
   ```bash
   python manage.py createsuperuser
   ```

6. **运行开发服务器**
   ```bash
   python manage.py runserver
   ```

7. **访问系统**
   - 前端页面: http://127.0.0.1:8000/
   - 管理后台: http://127.0.0.1:8000/admin/

## 主要特性

### 响应式设计
- 支持PC端和移动端访问
- 使用Bootstrap 5框架实现
- 自适应不同屏幕尺寸

### 安全性
- Django内置的安全机制
- CSRF保护
- XSS防护
- SQL注入防护

### 性能优化
- 数据库查询优化
- 静态文件压缩
- 图片懒加载
- 缓存机制

### 国际化支持
- 中文界面
- 时区设置 (Asia/Shanghai)
- 本地化日期时间格式

## 开发计划

### 已完成
- ✅ 项目初始化和基础配置
- ✅ 用户系统设计
- ✅ 数据模型设计
- ✅ 基础模板和静态文件
- ✅ URL路由配置

### 待开发
- 🔄 用户注册登录功能
- 🔄 景点展示和详情页
- 🔄 预约功能实现
- 🔄 搜索功能开发
- 🔄 评价系统实现
- 🔄 管理后台定制
- 🔄 单元测试
- 🔄 部署配置

## 技术特点

1. **模块化设计**: 采用Django app的模块化架构，便于维护和扩展
2. **RESTful API**: 为后续移动端开发提供API接口
3. **异步处理**: 支持异步任务处理，提高系统性能
4. **缓存策略**: 多层缓存策略提升系统响应速度
5. **日志系统**: 完善的日志记录和错误追踪

## 贡献指南

欢迎提交Issue和Pull Request来帮助改进项目。

## 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 联系方式

- 项目维护者: 沈亦豪
- 邮箱: 2756305374@qq.com
- 项目地址: syh2233/django-

---

*这是一个毕业设计项目，旨在展示Django Web开发的完整流程和最佳实践。*# django-

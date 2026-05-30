# 在线点餐系统 - 毕业设计项目

一个基于 **Django + 微信小程序** 开发的在线点餐系统，适合毕业设计答辩展示。

---

## 📋 项目概述

### 功能模块

**微信小程序端（用户端）：**
- 🏠 首页：菜品分类展示、菜品列表、热销推荐
- 🍱 菜品详情：查看菜品信息、选择数量、加入购物车
- 🛒 购物车：增减数量、删除商品、全选/取消、结算
- 📝 订单确认：确认订单信息、添加备注、提交订单
- 📋 订单管理：查看订单列表、订单状态跟踪、取消订单、确认收货
- 👤 个人中心：用户信息、订单入口、联系客服

**Django后端（管理端）：**
- 👥 用户管理：查看注册用户信息
- 📂 分类管理：菜品分类增删改查
- 🍳 菜品管理：菜品信息管理、图片上传、上下架
- 🛒 购物车管理：查看用户购物车
- 📦 订单管理：订单列表、订单详情、状态更新、批量操作
- 🔌 RESTful API：为小程序提供数据接口

### 技术栈

**后端：**
- Python 3.11
- Django 4.2.11
- Django REST Framework 3.15.1
- SQLite3（数据库，可升级为MySQL）
- django-cors-headers（跨域处理）

**前端：**
- 微信小程序原生开发
- WXML + WXSS + JavaScript

---

## 🗂️ 目录结构

```
在线订餐系统/
├── backend/                          # Django后端
│   ├── manage.py                    # Django管理脚本
│   ├── requirements.txt             # Python依赖
│   ├── init_data.py                 # 初始化数据脚本
│   ├── create_admin.py              # 创建管理员脚本
│   ├── db.sqlite3                   # SQLite数据库
│   ├── media/                       # 媒体文件（菜品图片）
│   │   └── dishes/                  # 菜品图片目录
│   ├── ordering_system/             # Django项目配置
│   │   ├── __init__.py
│   │   ├── settings.py              # 项目配置
│   │   ├── urls.py                  # 路由配置
│   │   ├── wsgi.py
│   │   └── asgi.py
│   └── api/                         # API应用
│       ├── __init__.py
│       ├── apps.py
│       ├── models.py                # 数据库模型
│       ├── views.py                 # API视图
│       ├── serializers.py           # 序列化器
│       ├── urls.py                  # API路由
│       ├── admin.py                 # 管理后台配置
│       └── migrations/              # 数据库迁移
│
└── miniprogram/                     # 微信小程序前端
    ├── app.js                       # 小程序入口
    ├── app.json                     # 全局配置
    ├── app.wxss                     # 全局样式
    ├── project.config.json          # 项目配置
    ├── sitemap.json
    ├── utils/                       # 工具函数
    │   ├── request.js               # 网络请求封装
    │   └── api.js                   # API接口封装
    └── pages/                       # 页面
        ├── index/                   # 首页
        ├── detail/                  # 菜品详情
        ├── cart/                    # 购物车
        ├── order/                   # 订单确认
        ├── orders/                  # 订单列表
        └── my/                      # 个人中心
```

---

## 🗄️ 数据库设计

### 数据表结构

**User（用户表）**
| 字段 | 类型 | 说明 |
|------|------|------|
| id | BigAutoField | 主键 |
| openid | CharField | 微信唯一标识 |
| nickname | CharField | 用户昵称 |
| avatar | CharField | 头像URL |
| phone | CharField | 手机号 |
| created_at | DateTimeField | 创建时间 |

**Category（分类表）**
| 字段 | 类型 | 说明 |
|------|------|------|
| id | BigAutoField | 主键 |
| name | CharField | 分类名称 |
| icon | CharField | 分类图标 |
| sort | IntegerField | 排序 |

**Dish（菜品表）**
| 字段 | 类型 | 说明 |
|------|------|------|
| id | BigAutoField | 主键 |
| name | CharField | 菜品名称 |
| description | TextField | 菜品描述 |
| price | DecimalField | 价格 |
| image | ImageField | 菜品图片 |
| category | ForeignKey | 所属分类 |
| is_hot | BooleanField | 是否热销 |
| is_on_sale | BooleanField | 是否上架 |
| created_at | DateTimeField | 创建时间 |

**Cart（购物车表）**
| 字段 | 类型 | 说明 |
|------|------|------|
| id | BigAutoField | 主键 |
| user | ForeignKey | 所属用户 |
| dish | ForeignKey | 菜品 |
| quantity | IntegerField | 数量 |
| created_at | DateTimeField | 创建时间 |

**Order（订单表）**
| 字段 | 类型 | 说明 |
|------|------|------|
| id | BigAutoField | 主键 |
| order_no | CharField | 订单号（唯一） |
| user | ForeignKey | 下单用户 |
| total_amount | DecimalField | 订单总金额 |
| status | IntegerField | 订单状态（0-5） |
| remark | TextField | 备注 |
| created_at | DateTimeField | 创建时间 |
| updated_at | DateTimeField | 更新时间 |

**OrderItem（订单项表）**
| 字段 | 类型 | 说明 |
|------|------|------|
| id | BigAutoField | 主键 |
| order | ForeignKey | 所属订单 |
| dish | ForeignKey | 菜品 |
| quantity | IntegerField | 数量 |
| price | DecimalField | 单价（下单时价格） |
| created_at | DateTimeField | 创建时间 |

### 订单状态说明
- 0: 待付款
- 1: 待接单
- 2: 制作中
- 3: 待取餐
- 4: 已完成
- 5: 已取消

---

## 🚀 快速开始

### 一、后端启动

#### 1. 进入后端目录
```bash
cd backend
```

#### 2. 安装依赖（已安装可跳过）
```bash
pip install -r requirements.txt
```

#### 3. 数据库迁移（已执行可跳过）
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 4. 初始化数据（已执行可跳过）
```bash
python init_data.py
```

#### 5. 创建管理员（已创建可跳过）
```bash
python create_admin.py
```

#### 6. 启动Django服务
```bash
python manage.py runserver 0.0.0.0:8000
```

#### 7. 访问管理后台
打开浏览器访问：http://localhost:8000/admin/
- 用户名：`admin`
- 密码：`admin123456`

---

### 二、小程序端启动

#### 1. 下载并安装微信开发者工具
https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html

#### 2. 导入项目
- 打开微信开发者工具
- 选择"导入项目"
- 项目目录选择：`miniprogram` 文件夹
- AppID 选择"测试号"或使用自己的AppID
- 点击"导入"

#### 3. 配置后端地址
修改 `miniprogram/app.js` 中的 `baseUrl`：
```javascript
globalData: {
  baseUrl: 'http://你的电脑IP:8000/api',  // 确保和Django服务地址一致
  ...
}
```

#### 4. 关闭域名校验
- 点击开发者工具右上角"详情"
- 选择"本地设置"
- 勾选"不校验合法域名、web-view（业务域名）、TLS版本以及HTTPS证书"

#### 5. 预览运行
点击工具栏的"编译"按钮即可预览小程序。

---

## 🔌 API接口文档

### 基础地址
`http://localhost:8000/api`

### 用户接口
| 方法 | 接口 | 说明 |
|------|------|------|
| POST | `/users/login/` | 用户登录/注册 |
| GET | `/users/{id}/` | 获取用户信息 |
| PUT | `/users/{id}/` | 更新用户信息 |

### 分类接口
| 方法 | 接口 | 说明 |
|------|------|------|
| GET | `/categories/` | 获取所有分类 |
| GET | `/categories/list_with_dishes/` | 获取分类及菜品列表 |

### 菜品接口
| 方法 | 接口 | 说明 |
|------|------|------|
| GET | `/dishes/` | 获取菜品列表 |
| GET | `/dishes/{id}/` | 获取菜品详情 |

**查询参数：**
- `category`: 分类ID
- `on_sale`: 只显示上架商品（1=true）
- `hot`: 只显示热销商品（1=true）

### 购物车接口
| 方法 | 接口 | 说明 |
|------|------|------|
| GET | `/carts/?user_id={user_id}` | 获取用户购物车 |
| POST | `/carts/` | 添加到购物车 |
| POST | `/carts/update_quantity/` | 更新数量 |
| POST | `/carts/clear/` | 清空购物车 |

### 订单接口
| 方法 | 接口 | 说明 |
|------|------|------|
| GET | `/orders/?user_id={user_id}` | 获取用户订单 |
| GET | `/orders/{id}/` | 获取订单详情 |
| POST | `/orders/create_order/` | 创建订单 |
| POST | `/orders/{id}/update_status/` | 更新订单状态 |

---

## 🎯 使用流程演示

### 用户端流程
1. 打开小程序 → 自动登录并获取用户信息
2. 首页浏览菜品 → 点击分类切换菜品列表
3. 点击菜品 → 进入详情页 → 选择数量 → 加入购物车
4. 点击购物车图标 → 查看购物车 → 增减数量 → 去结算
5. 确认订单 → 添加备注 → 提交订单
6. 订单页面查看订单状态 → 等待商家接单 → 制作中 → 待取餐
7. 取餐完成 → 确认收货 → 订单完成

### 管理端流程
1. 登录后台管理系统 http://localhost:8000/admin/
2. 分类管理：添加/编辑/删除菜品分类
3. 菜品管理：添加菜品、上传图片、设置价格、上下架
4. 订单管理：查看新订单 → 接单 → 更新制作状态 → 完成订单
5. 用户管理：查看注册用户信息

---

## 💡 答辩展示要点

### 项目亮点
1. **完整的业务流程**：从浏览菜品到下单支付的完整闭环
2. **清晰的代码结构**：前后端分离，模块化设计，代码注释完善
3. **美观的UI设计**：简洁清爽的界面，良好的用户体验
4. **完整的数据库设计**：6张数据表，关系清晰
5. **RESTful API规范**：标准的REST接口，前后端分离架构
6. **管理后台功能**：Django自带的Admin后台，功能强大

### 可扩展功能
- 接入微信支付
- 接入微信登录获取真实openid
- 消息推送（订单状态变更通知）
- 优惠券、满减活动
- 评价系统
- 商家端APP/小程序
- 数据库升级为MySQL
- 部署到服务器

---

## 📝 常见问题

### 1. 小程序无法连接到后端？
- 确保Django服务已启动
- 检查小程序中baseUrl配置是否正确
- 确保电脑和手机在同一局域网
- 关闭电脑防火墙
- 开发者工具中勾选"不校验合法域名"

### 2. 菜品图片不显示？
- 检查`media`目录是否存在
- 检查`settings.py`中的`MEDIA_URL`和`MEDIA_ROOT`配置
- 检查URL配置中是否添加了static/media的路由

### 3. 数据库迁移出错？
删除`api/migrations/`目录下除`__init__.py`外的所有文件，然后重新执行：
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. 如何重置数据？
删除`db.sqlite3`文件，然后重新执行迁移和初始化脚本。

---

## 📞 技术支持

如有问题，可参考：
- Django官方文档：https://docs.djangoproject.com/zh-hans/4.2/
- Django REST Framework：https://www.django-rest-framework.org/
- 微信小程序文档：https://developers.weixin.qq.com/miniprogram/dev/framework/

---

**祝答辩顺利！🎓**

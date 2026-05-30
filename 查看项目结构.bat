@echo off
echo ========================================
echo      在线点餐系统 - 项目结构
echo ========================================
echo.

cd /d "%~dp0"

echo 项目根目录: %cd%
echo.
echo ├─ backend/                    # Django后端
echo │  ├─ manage.py                # Django管理脚本
echo │  ├─ requirements.txt         # Python依赖
echo │  ├─ init_data.py             # 初始化数据脚本
echo │  ├─ create_admin.py          # 创建管理员脚本
echo │  ├─ db.sqlite3               # SQLite数据库
echo │  ├─ media/                   # 媒体文件
echo │  │  └─ dishes/               # 菜品图片
echo │  ├─ ordering_system/         # 项目配置
echo │  │  ├─ settings.py
echo │  │  ├─ urls.py
echo │  │  └─ ...
echo │  └─ api/                     # API应用
echo │     ├─ models.py             # 数据库模型
echo │     ├─ views.py              # API视图
echo │     ├─ serializers.py        # 序列化器
echo │     ├─ admin.py              # 管理后台
echo │     └─ urls.py               # API路由
echo │
echo └─ miniprogram/                # 微信小程序
echo    ├─ app.js
echo    ├─ app.json
echo    ├─ app.wxss
echo    ├─ utils/
echo    │  ├─ request.js
echo    │  └─ api.js
echo    └─ pages/
echo       ├─ index/                # 首页
echo       ├─ detail/               # 菜品详情
echo       ├─ cart/                 # 购物车
echo       ├─ order/                # 订单确认
echo       ├─ orders/               # 订单列表
echo       └─ my/                   # 个人中心
echo.
echo ========================================
echo.
echo 数据库表:
echo   - User (用户表)
echo   - Category (分类表)
echo   - Dish (菜品表)
echo   - Cart (购物车表)
echo   - Order (订单表)
echo   - OrderItem (订单项表)
echo.
pause

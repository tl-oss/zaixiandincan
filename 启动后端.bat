@echo off
echo ========================================
echo      在线点餐系统 - 后端启动脚本
echo ========================================
echo.

cd /d "%~dp0backend"

echo [1/3] 检查Python环境...
python --version
if errorlevel 1 (
    echo 错误：未检测到Python环境，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo [2/3] 检查依赖...
pip show django >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖...
    pip install -r requirements.txt
) else (
    echo 依赖已安装
)

echo.
echo [3/3] 启动Django服务...
echo.
echo 管理后台地址: http://localhost:8000/admin/
echo 管理员账号: admin
echo 管理员密码: admin123456
echo.
echo API地址: http://localhost:8000/api/
echo.
echo 按 Ctrl+C 停止服务
echo ========================================
echo.

python manage.py runserver 0.0.0.0:8000

pause

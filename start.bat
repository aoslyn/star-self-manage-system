@echo off
echo =================项目自动部署启动脚本=================
echo 1.创建虚拟环境
python -m venv venv
call venv\Scripts\activate.bat

echo 2.安装Flask相关依赖
pip install flask flask-sqlalchemy flask-migrate

echo 3.初始化数据库
set FLASK_APP=app.py
flask db init
flask db migrate -m "初始化全部数据表"
flask db upgrade
python init_user.py

echo =====================================================
echo 服务启动完成！访问地址：http://127.0.0.1:5000
echo 关闭此窗口即可停止服务
echo =====================================================
flask run
pause
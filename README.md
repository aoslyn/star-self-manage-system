# 星流自我管理系统（Flask实训项目）
## 项目简介
本项目使用Python Flask框架开发，整合番茄计时、每日任务、月度计划、心情日记功能，是面向个人的自律管理工具。项目采用蓝图拆分各业务模块，使用SQLAlchemy搭建数据表，实现登录权限校验，不同用户数据隔离存储。
技术栈：Python、Flask、SQLAlchemy、SQLite、原生HTML/CSS/JS

## 本地运行步骤
下方代码块内的命令，请依次复制粘贴到终端执行
### 1. 拉取项目源码
```bash
git clone https://github.com/aoslyn/star-self-manage-system.git
cd star-self-manage-system-main
```


### 2. 配置虚拟环境（Windows）
```powershell
python -m venv venv
.\venv\Scripts\Activate
pip install flask flask-sqlalchemy flask-migrate
```


### 3. 初始化数据库
```powershell
$env:FLASK_APP="app.py"
flask db init
flask db migrate -m "初始化全部数据表"
flask db upgrade
python init_user.py
```


### 4. 启动项目
执行 python app.py
浏览器登录地址：http://127.0.0.1:5000/auth/login


## 测试账号
账号：test
密码：123456


## 功能清单
1. 用户登录身份校验
2. 今日待办任务增删改查
3. 番茄计时器与专注时长统计
4. 月度中长期计划管理
5. 心情日记编辑与查看


## 项目亮点
1. 业务拆分多独立蓝图，代码分层清晰，方便后续拓展新功能
2. 全局登录拦截逻辑，未登录用户自动跳转登录页
3. 所有业务数据表绑定用户ID外键，各账号数据互不干扰
4. 采用Flask-Migrate管理数据库结构，更换设备可一键生成数据表
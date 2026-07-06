from flask import Flask, render_template, session, redirect, url_for,request
from flask_migrate import Migrate
from config import Config
from models import db

# 导入全部5个新版业务蓝图（无任何旧文件导入）
from auth import auth
from task import task
from plan import plan
from pomodoro import pomodoro
from diary import diary

app = Flask(__name__)
# 加载数据库配置
app.config.from_object(Config)
# 会话密钥，登录状态保持必需
app.secret_key = "xingcheng_star_202607_secret_key"

# 初始化数据库迁移
db.init_app(app)
migrate = Migrate(app, db)

# 全局登录拦截器：未登录自动跳转登录页
@app.before_request
def login_check():
    # 登录接口放行，无需校验
    if request.path == "/auth/login":
        return
    # session无用户ID，跳转到登录页面
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

# 注册五大功能蓝图，独立接口前缀隔离
app.register_blueprint(auth, url_prefix="/auth")
app.register_blueprint(task, url_prefix="/task")
app.register_blueprint(plan, url_prefix="/plan")
app.register_blueprint(pomodoro, url_prefix="/pomodoro")
app.register_blueprint(diary, url_prefix="/diary")

# 页面路由（前端HTML页面跳转）
# 首页总入口：今日星盘
@app.route('/')
def index():
    return render_template("index.html")

# 今日星轨页面
@app.route("/today")
def today_page():
    return render_template("today.html")

# 星辰蓝图月度规划页面
@app.route("/month")
def month_page():
    return render_template("month.html")

# 专注星流番茄钟页面
@app.route("/focus")
def focus_page():
    return render_template("pomodoro.html")

# 心灵星语日记页面
@app.route("/note")
def note_page():
    return render_template("diary.html")

if __name__ == '__main__':
    app.run(debug=True)
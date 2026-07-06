from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# 1. 用户表 仅单个固定账号使用，不用注册
class User(db.Model):
    __tablename__ = "user"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(32), unique=True, nullable=False)
    password = db.Column(db.String(32), nullable=False)
    create_time = db.Column(db.DateTime, default=datetime.now)

# 2.今日星轨 每日待办任务表
class TodayTask(db.Model):
    __tablename__ = "today_task"
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(500), nullable=False)
    tag_type = db.Column(db.String(20), nullable=False)  #工作、生活、学习、娱乐、社交
    is_finish = db.Column(db.Boolean, default=False)
    create_date = db.Column(db.Date, default=datetime.now().date())
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

# 3.星辰蓝图 月度目标分类表
class MonthPlan(db.Model):
    __tablename__ = "month_plan"
    id = db.Column(db.Integer, primary_key=True)
    classify_name = db.Column(db.String(20), nullable=False) #五大分类
    plan_content = db.Column(db.Text, nullable=False)
    finish_item = db.Column(db.Text, default="") #已经完成的条目
    year_month = db.Column(db.String(20), nullable=False) #格式 2026-07
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))

# 4.专注星流 番茄计时记录表
class PomodoroRecord(db.Model):
    __tablename__ = "pomodoro_record"
    id = db.Column(db.Integer, primary_key=True)
    task_bind_id = db.Column(db.Integer, db.ForeignKey("today_task.id")) #绑定今日任务
    duration = db.Column(db.Integer, nullable=False) #本次分钟数
    record_date = db.Column(db.Date, default=datetime.now().date())
    create_time = db.Column(db.DateTime, default=datetime.now)

# 5.心灵星语 心情日记表
class Diary(db.Model):
    __tablename__ = "diary"
    id = db.Column(db.Integer, primary_key=True)
    mood = db.Column(db.String(20), nullable=False) #开心、平静、疲惫、奋斗
    article = db.Column(db.Text, nullable=False)
    write_date = db.Column(db.Date, default=datetime.now().date())
    create_time = db.Column(db.DateTime, default=datetime.now)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
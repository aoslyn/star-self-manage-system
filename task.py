from flask import Blueprint, request, jsonify, session
from models import db, TodayTask
from datetime import date

task = Blueprint("task", __name__)

# 所有uid获取放到每个接口函数内部，不要写在文件顶部全局
@task.route("/list", methods=["GET"])
def get_task_list():
    uid = session.get("user_id")
    today = date.today()
    task_list = TodayTask.query.filter_by(user_id=uid, create_date=today).all()
    res = []
    for item in task_list:
        res.append({
            "id": item.id,
            "content": item.content,
            "tag_type": item.tag_type,
            "is_finish": item.is_finish
        })
    return jsonify({"code": 200, "data": res})

# 新增任务
@task.route("/add", methods=["POST"])
def add_task():
    uid = session.get("user_id")
    data = request.get_json()
    new_task = TodayTask(
        content=data["content"],
        tag_type=data["tag_type"],
        user_id=uid,
        create_date=date.today()
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify({"code": 200, "msg": "添加任务成功"})

# 修改完成状态
@task.route("/toggle/<int:tid>", methods=["PUT"])
def toggle_finish(tid):
    uid = session.get("user_id")
    task_item = TodayTask.query.filter_by(id=tid, user_id=uid).first()
    if task_item:
        task_item.is_finish = not task_item.is_finish
        db.session.commit()
    return jsonify({"code": 200, "msg": "状态更新成功"})

# 删除单条任务
@task.route("/del/<int:tid>", methods=["DELETE"])
def del_task(tid):
    uid = session.get("user_id")
    task_item = TodayTask.query.filter_by(id=tid, user_id=uid).first()
    if task_item:
        db.session.delete(task_item)
        db.session.commit()
    return jsonify({"code": 200, "msg": "删除成功"})

# 一键清空已完成任务
@task.route("/clear_finish", methods=["DELETE"])
def clear_finish():
    uid = session.get("user_id")
    today = date.today()
    finish_tasks = TodayTask.query.filter_by(user_id=uid, create_date=today, is_finish=True).all()
    for t in finish_tasks:
        db.session.delete(t)
    db.session.commit()
    return jsonify({"code": 200, "msg": "已清空全部完成任务"})
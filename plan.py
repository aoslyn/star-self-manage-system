from flask import Blueprint, request, jsonify, session
from models import db, MonthPlan
from datetime import datetime

plan = Blueprint("plan", __name__)

@plan.route("/list", methods=["GET"])
def get_month_plan():
    uid = session.get("user_id")
    now = datetime.now()
    month_str = f"{now.year}-{now.month:02d}"
    plan_list = MonthPlan.query.filter_by(user_id=uid, year_month=month_str).all()
    res = []
    for p in plan_list:
        res.append({
            "id": p.id,
            "classify_name": p.classify_name,
            "plan_content": p.plan_content,
            "finish_item": p.finish_item
        })
    return jsonify({"code": 200, "data": res})

@plan.route("/save", methods=["POST"])
def save_plan():
    uid = session.get("user_id")
    data = request.get_json()
    now = datetime.now()
    month_str = f"{now.year}-{now.month:02d}"
    exist = MonthPlan.query.filter_by(
        user_id=uid,
        classify_name=data["classify_name"],
        year_month=month_str
    ).first()
    if exist:
        exist.plan_content = data["plan_content"]
        exist.finish_item = data["finish_item"]
    else:
        new_plan = MonthPlan(
            classify_name=data["classify_name"],
            plan_content=data["plan_content"],
            finish_item=data["finish_item"],
            year_month=month_str,
            user_id=uid
        )
        db.session.add(new_plan)
    db.session.commit()
    return jsonify({"code": 200, "msg": "月度蓝图保存成功"})
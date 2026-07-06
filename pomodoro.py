from flask import Blueprint, request, jsonify, session
from models import db, PomodoroRecord
from datetime import date

pomodoro = Blueprint("pomodoro", __name__)

@pomodoro.route("/add", methods=["POST"])
def add_record():
    uid = session.get("user_id")
    data = request.get_json()
    record = PomodoroRecord(
        task_bind_id=data["task_bind_id"],
        duration=data["duration"],
        record_date=date.today(),
        user_id=uid
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({"code": 200, "msg": "专注记录已保存"})

@pomodoro.route("/today_total", methods=["GET"])
def get_today_total():
    uid = session.get("user_id")
    today = date.today()
    records = PomodoroRecord.query.filter_by(record_date=today, user_id=uid).all()
    total_min = sum(r.duration for r in records)
    count = len(records)
    return jsonify({
        "code": 200,
        "total_minute": total_min,
        "pomodoro_count": count
    })
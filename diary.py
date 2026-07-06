from flask import Blueprint, request, jsonify, session
from models import db, Diary
from datetime import date

diary = Blueprint("diary", __name__)

@diary.route("/today", methods=["GET"])
def get_today_diary():
    uid = session.get("user_id")
    today = date.today()
    diary_item = Diary.query.filter_by(user_id=uid, write_date=today).first()
    if not diary_item:
        return jsonify({"code": 200, "data": None})
    res = {
        "id": diary_item.id,
        "mood": diary_item.mood,
        "article": diary_item.article
    }
    return jsonify({"code": 200, "data": res})

@diary.route("/save", methods=["POST"])
def save_diary():
    uid = session.get("user_id")
    data = request.get_json()
    today = date.today()
    exist = Diary.query.filter_by(user_id=uid, write_date=today).first()
    if exist:
        exist.mood = data["mood"]
        exist.article = data["article"]
    else:
        new_diary = Diary(
            mood=data["mood"],
            article=data["article"],
            write_date=today,
            user_id=uid
        )
        db.session.add(new_diary)
    db.session.commit()
    return jsonify({"code": 200, "msg": "今日心语收藏成功"})

@diary.route("/history", methods=["GET"])
def get_history():
    uid = session.get("user_id")
    diary_list = Diary.query.filter_by(user_id=uid).order_by(Diary.write_date.desc()).all()
    res = []
    for d in diary_list:
        res.append({
            "id": d.id,
            "write_date": str(d.write_date),
            "mood": d.mood,
            "preview": d.article[:20]
        })
    return jsonify({"code": 200, "data": res})
from flask import Blueprint, request, redirect, render_template, session, url_for, jsonify
from models import db, User

auth = Blueprint("auth", __name__)

# 登录页面渲染+账号校验
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username, password=password).first()
        if user:
            session["user_id"] = user.id
            return redirect(url_for("index"))
        else:
            msg = "账号或密码错误，请重新输入"
            return render_template("login.html", msg=msg)
    return render_template("login.html")

# 退出登录
@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
from app import app
from models import db, User

# 绑定Flask上下文
with app.app_context():
    # 检查账号是否存在
    admin = User.query.filter_by(username="test").first()
    if not admin:
        new_user = User(username="test", password="123456")
        db.session.add(new_user)
        db.session.commit()
        print("✅ 管理员账号创建成功：test / 123456")
    else:
        print("ℹ️ 管理员账号已存在，无需重复创建")
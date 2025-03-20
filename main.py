from flask import Flask, jsonify# type: ignore
from models import *
from flask_jwt_extended import JWTManager #type:ignore
from routs.a_routs import admin_bp
from routs.u_routs import user_bp
from flask_cors import CORS #type:ignore


app=Flask(__name__)
CORS(app)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///db.sqlite3"
db.init_app(app)
app.config["JWT_SECRET_KEY"]="1234"
jwt=JWTManager(app)

with app.app_context():
    db.create_all()
    Admin.create_admin()

app.register_blueprint(admin_bp,url_prefix='/admin')
app.register_blueprint(user_bp,url_prefix='/user')

@app.route("/")
def home():
    return jsonify({"message":"Welcome Dev"})
if __name__=="__main__":
    app.run(debug=True)
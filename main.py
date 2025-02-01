from flask import Flask # type: ignore
from models import *
from routs.a_routs import admin_bp
from routs.u_routs import user_bp


app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///db.sqlite3"
db.init_app(app)
app.app_context().push()
app.register_blueprint(admin_bp,url_prefix='/admin')
app.register_blueprint(user_bp,url_prefix='/user')

@app.route("/")
def home():
    return "Welcome Dev"
if __name__=="__main__":
    app.run(debug=True)
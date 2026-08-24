import os
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
from models import db, bcrypt
from routes.analyze import analyze_bp
from routes.resume import resume_bp
from routes.history import history_bp
from routes.auth import auth_bp

load_dotenv()

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///skillgap.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")

db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

app.register_blueprint(auth_bp)
app.register_blueprint(analyze_bp)
app.register_blueprint(resume_bp)
app.register_blueprint(history_bp)


@app.route("/")
def home():
    return "AI Skill Gap Analyzer Backend Running Successfully"


with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
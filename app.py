from flask import Flask, render_template, request, redirect
from models import db, User
from config import Config
from flask_migrate import Migrate
import os

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)   # 👈 add this line

# ❌ Remove db.create_all() – migrations will handle this
# with app.app_context():
#     db.create_all()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form["username"]
        new_user = User(name=username)
        db.session.add(new_user)
        db.session.commit()

        # Save user list into an environment variable
        users = [user.name for user in User.query.all()]
        os.environ["USER_LIST"] = ",".join(users)

        return redirect("/")  # reload the page

    users = User.query.all()
    return render_template("index.html", users=users)

@app.route("/env")
def show_env():
    return os.environ.get("USER_LIST", "No users yet")

if __name__ == "__main__":
    app.run(debug=True)




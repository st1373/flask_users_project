from flask_sqlalchemy import SQLAlchemy

# Create a database object
db = SQLAlchemy()

# Define a "User" table with id and name
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)   # unique ID
    name = db.Column(db.String(80), nullable=False)  # user name

    def __repr__(self):
        return f"<User {self.name}>"

from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(30))
    role = db.Column(db.String(100))
    email = db.Column(db.String(40))

@app.route("/")
def hello_world():
    return "hello world"
@app.route("/add")
def add():
    admin = User(name = "Divjot_Kaur", role = "admin", email = "admin@gmail.com")
    db.session.add(admin)
    db.session.commit()
    return "<p>data added</p>"
@app.route("/show")
def show():
    # user = User.query.all()
    # for i in user:
    #     print(i.name,"->",i.role)
    #     print("#####")
        # print(i.role)

    # print(user)
    user = User.query.filter_by(id ='1').first()
    return f"<p> {user.name}</p>"
@app.route("/show_all")
def show_all():
    users = User.query.all()
    return render_template("index.html",users = users)
@app.route("/show_f")
def show_f():
    users = User.query.filter(User.email.like("%gmail.com")).all() 
    return render_template("index.html",users = users)
# @app.route("/update")
# def update():
#      user = User.query.get(1)
#      user.name ="dj"
#      db.session.commit()
#      return f"<p>{user.name}</p>"
@app.route("/update/<name_new>")
def update(name_new):
     user = User.query.get(3)
     user.name = name_new
     db.session.commit()
     return "updated"
@app.route("/update_role/<role>")
def update_role(role):
     user = User.query.get(3)
     user.role = role
     db.session.commit()
     return "updated"
@app.route("/update_email/<email>")
def update_email(email):
     user = User.query.get(3)
     user.email = email
     db.session.commit()
     return "updated"

@app.route("/delete/<int:id>")
def delete(id):
      user = User.query.get(id)
      db.session.delete(user)
      db.session.commit()
      return "deleted"
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug = True)
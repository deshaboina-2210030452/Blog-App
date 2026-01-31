import datetime

from flask import Flask,render_template,request,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///blog.db'

db=SQLAlchemy(app)
class Blog(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100),nullable=False)
    body=db.Column(db.Text,nullable=False)
    created_at=db.Column(db.DateTime,default=datetime)

class Admin(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    username=db.Column(db.String(100),nullable=False)
    password=db.Column(db.String(100),nullable=False)


@app.route("/")
def home():
    posts=Blog.query.all()
    return render_template("home.html",posts=posts)

@app.route("/post/<int:id>")
def post_by_id(id):
    post=Blog.query.get(id)
    return render_template("search.html",post=post)

@app.route("/new",methods=["GET","POST"])
def new_post():
    if request.method=="POST":
        title=request.form["title"]
        body=request.form["blog"]
        date_str = request.form.get("created_at")
        date_obj=datetime.datetime.now()
        if date_str:
            date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d')
        new_post_c=Blog(title=title,body=body,created_at=date_obj)
        db.session.add(new_post_c)
        db.session.commit()
        return redirect(url_for("home"))
    return render_template("new_post.html")
#
# @app.route("/new_admin",methods=["GET","POST"])
# def new_admin():
#     if request.method=="POST":
#         username=request.form["username"]
#         password=request.form["password"]
#         new_admin_c=Admin(username=username,password=password)
#         Admin.session.add(new_admin_c)
#         Admin.session.commit()
#         return redirect(url_for("admin_check"))
# @app.route("/admin_check",methods=["GET","POST"])
# def admin_check():
#     if request.method=="POST":
#         username=request.form["username"]
#         password=request.form["password"]
#         record=Admin.quary.find_one({"username":username,"password":password})
#         if record:
#             return render_template("admin_dashboard.html",record=record)
#         else:
#             return render_template("admin_check.html")
#
@app.route("/admin/delete/<int:id>", methods=["POST"])
def delete(id):
    post=Blog.query.get(id)
    if post:
        
        db.session.delete(post)
        db.session.commit()
        return redirect(url_for("home"))

    return redirect(url_for("home"))
#

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)









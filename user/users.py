from flask import Blueprint, render_template, request
from user.forms import RegisterForm, LoginForm

users_bp = Blueprint("users", __name__, url_prefix="/user")


@users_bp.route("/")
def main():
    reg_url = "<br><a href='/user/register'>Зарегестрироваться</a><br>"
    login_url = "<br><a href='/user/login'>Авторизоваться</a><br>"
    return f"Добр пожаловать на наш сайт {reg_url + login_url}"



users = []

@users_bp.route("/register", methods=["GET", "POST"])
def register_user():
    form = RegisterForm()
    if request.method == "POST":
        if form.validate_on_submit():
            name = form.name.data
            email = form.email.data
            password = form.password1.data
            users.append({"name": name, "email": email, "password": password})
            print(users)
            return "Регистрация прошла успешно"
    return render_template("register.html", form=form)


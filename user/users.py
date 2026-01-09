from flask import Blueprint, render_template, request
from user.forms import RegisterForm, LoginForm

users_bp = Blueprint("users", __name__, url_prefix="/user")


@users_bp.route("/")
def main():
    reg_url = "<br><a href='/user/register'>Зарегестрироваться</a><br>"
    login_url = "<br><a href='/user/login'>Авторизоваться</a><br>"
    return f"Добр пожаловать на наш сайт {reg_url + login_url}"



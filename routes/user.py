from flask import Blueprint, render_template

#Buleprint -> 객체생성은 왜??
#'user'는 Blueprint 이름, __name__은 현재 파일 이름, url_prefix 는 접두 경로
user_bp = Blueprint('user', __name__, url_prefix='/user')


#라우터 정의
@user_bp.route('/<username>') #/지수
def profile(username):
  return render_template('user.html', username=username)
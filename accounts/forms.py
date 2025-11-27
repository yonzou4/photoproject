from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

# djangoが用意してくれているユーザー登録用のパーツUserCreationFormと
# 前回作ったこのサイト専用のユーザー型定義を関連させて
# このサイト専用のフォーム定義を作り上げる
class CustomUserCreationForm(UserCreationForm):
    # このクラスの中にはMetaというクラスが内包されており、
    # ここで今回フォームとして使うmodelとfieldを指定できる。
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2')
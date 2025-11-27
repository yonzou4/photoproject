from django.urls import path
from . import views
# djangoが元々用意してくれている
# ログイン・ログアウト用のビューをインポート
from django.contrib.auth import views as auth_views

app_name = 'accounts'

urlpatterns = [
    # サインアップ（会員登録）を開始するときのビュー
    path('signup/',
         views.SignUpView.as_view(),
         name = 'signup'),

    # サインアップが完了したときのビュー
    path('sign_success/',
         views.SignUpSuccessView.as_view(),
         name = 'signup_success'),

    # ログイン画面のビュー
    # 今回はdjango提供のLoginViewをそのまま使うので別途views.pyは編集しない。
    # しかしオリジナルで用意したテンプレートlogin.htmlは使いたいので、
    # as_view()として呼び出す際にキーワード引数としてtemplate_nameを
    # 指定してしまうテクニックをつかった。
    path('login/',
         auth_views.LoginView.as_view(template_name='login.html'),
         name = 'login'),

    # ログアウト完了画面のビュー
    path('logout/',
         auth_views.LogoutView.as_view(template_name='logout.html'),
         name = 'logout'),
]
from django.urls import path
from . import views

# URLの逆引きに使うアプリ名
app_name = 'photo'

# 各view（ピコ太郎）へ向かうためのpath（経路）を作る
urlpatterns = [
    path('',
         views.IndexView.as_view(),
         name = 'index'
         ),
    path('post/',
         views.CreatePhotoView.as_view(),
         name = 'post'),
    path('post_done/',
         views.PostSuccessView.as_view(),
         name = 'post_done'),
]
from django.contrib import admin
from .models import CustomUser

# 元々CustomUser型は13種類のカラムを持っているが、
# 全部表示すると邪魔なので、管理サイト上では
# 「id」と「username」の2つに絞って表示することにする。
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username')
    list_display_links = ('id', 'username')

# 管理サイトで使用するモデルとして登録
admin.site.register(CustomUser, CustomUserAdmin)

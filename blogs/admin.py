from django.contrib import admin

import blogs
from .models import Blog,Comment
# Register your models here.
admin.site.register(Blog)
admin.site.register(Comment)
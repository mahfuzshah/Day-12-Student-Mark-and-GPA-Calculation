
from django.contrib import admin
from django.urls import path
from myApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', studentMarkPage, name='student_mark'),
    path('student_gpa', studentGpa, name='student_gpa'),
]
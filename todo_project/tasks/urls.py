from django.urls import path
from tasks.views import *

urlpatterns = [
    path('', register, name='register'),
    path('login', login_page, name='login'),
    path('home/', home_page, name='home'),
    path('logout/', logout_page, name='logout'),
    path('task_list/', task_list, name='task_list'),
    path('add_task/', add_task, name='add_task'),
    path('update_task/<str:id>', update_task, name='update_task'),
    path('delete_task/<str:id>', delete_task, name='delete_task'),
    path('view_task/<str:id>', view_task, name='view_task'),

]

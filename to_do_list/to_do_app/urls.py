from django.urls import path
from . import views

urlpatterns = [
    # path('', views.index, name='index'),
    path('', views.all_tasks, name='all_tasks'),
    path('create_task/', views.create_task, name='create_task'),
    path('delete_all_tasks/', views.delete_all_tasks, name='delete_all_tasks'),
    path('delete_task/<id>/', views.delete_task, name='delete_task'),
    path('edit_task/<id>/', views.edit_task, name='edit_task'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]
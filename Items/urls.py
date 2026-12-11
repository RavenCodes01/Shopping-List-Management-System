from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.list, name='list'),
    path('create/', views.slist_create, name='slist_create'),
    path('detail/<int:pk>/', views.detail, name='detail'),
    path('update/<int:pk>/', views.slist_update, name='slist_update'),
    path('delete/<int:pk>/', views.slist_delete, name='slist_delete'),
    path('detail/<int:pk>/add-item/', views.item_create, name='item_create'),
    path('item/update/<int:pk>/', views.item_update, name='item_update'),
    path('welcome/', views.welcome, name='welcome'),
    path('login/', views.user_login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.user_logout, name='logout'),
]
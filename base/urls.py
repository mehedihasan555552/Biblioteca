from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    
    path('register/', views.register, name='register'),
    path('login/', views.userlogin, name='login'),
    path('logout/', views.userlogout, name='logout'),
    path('add-books/', views.Add_Books, name="add_books"),
    path("add-books/<int:pk>/delete/", views.Add_BooksDeleteView, name="add_books"),
    path('allbooks/', views.AllBooks, name='allbooks'),
    path('search/', views.Search, name='search'),
    path('reserve/<int:pk>/', views.reserve, name='reserve'),
    path('unreserve/', views.Unreserve, name='unreserve'),
    path('unreserve/<int:pk>/', views.unreserve, name='unreserves'),

    path('all-user/', views.AllUser, name='alluser'),
    path('unban-user/<int:pk>/', views.UnbanUser, name='unbanuser'),

    

]
 
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
 
 
urlpatterns = [
    path('', views.home, name='home'),
 
    # Authentication
    path('signup/', views.signup, name='signup'),
 
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),
 
    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
 
    # Book CRUD
    path('books/', views.book_list, name='book_list'),
 
    path('books/add/', views.book_create, name='book_create'),
 
    path('books/<int:pk>/', views.book_detail, name='book_detail'),
 
    path(
        'books/<int:pk>/edit/',
        views.book_update,
        name='book_update'
    ),
 
    path(
        'books/<int:pk>/delete/',
        views.book_delete,
        name='book_delete'
    ),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('books/<int:pk>/review/', views.book_review, name='book_review'),

    path(
        'api/summary/',
        views.book_summary_api,
        name='book_summary_api'
        ),  
]
 
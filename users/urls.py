from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views


urlpatterns =[
    # path('', include('users.urls')),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/',auth_views.LogoutView.as_view(template_name='users/logout.html'), name='logout'),
    path('client-page/', views.client_page, name='client-page'),
    path('lawyer-page/', views.lawyer_page, name='lawyer-page'),

]
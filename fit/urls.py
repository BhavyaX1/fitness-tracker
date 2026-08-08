from django.urls import path
from django.contrib.auth import views as auth_views
from . import views 

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Logging
    path('log/food/', views.log_food, name='log_food'),
    path('add/food/', views.add_food_item, name='add_food_item'), 
    # --------------------------------------------------
    path('log/exercise/', views.log_exercise, name='log_exercise'),
    path('log/weight/', views.log_weight, name='log_weight'),

    # Deleting
    path('delete/food/<int:id>/', views.delete_food_log, name='delete_food'),
    path('delete/exercise/<int:id>/', views.delete_exercise_log, name='delete_exercise'),
    path('delete/weight/<int:id>/', views.delete_weight_log, name='delete_weight'),
]
from django.urls import path
from . import views

urlpatterns = [
    # User registration
    path('register/', views.UserRegistrationView.as_view(), name='user-register'),

    # User list and detail
    path('', views.UserListView.as_view(), name='user-list'),
    path('<int:id>/', views.UserDetailView.as_view(), name='user-detail'),

    # Balance operations
    path('<int:user_id>/increase-balance/', views.increase_balance, name='increase-balance'),
    path('<int:user_id>/balance/', views.get_user_balance, name='get-balance'),
]
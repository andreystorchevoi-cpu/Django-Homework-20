
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    CategoryViewSet,
    TaskViewSet,
    SubTaskViewSet,
    LoginView,
    RegistrationView,
    RefreshView,
    LogoutView
)


router = DefaultRouter()

router.register(r'categories', CategoryViewSet, basename='category')
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'subtasks', SubTaskViewSet, basename='subtask')


urlpatterns = [
    path('api/register/', RegistrationView.as_view(), name='register'),

    path('', include(router.urls)),
    path('api/refresh/', RefreshView.as_view(), name='refresh'),
    path('api/logout/', LogoutView.as_view(), name='logout'),
    path('api/login/', LoginView.as_view(), name='login'),
]




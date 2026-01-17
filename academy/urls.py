from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import home, api_root_view, BuildingViewSet, TeacherViewSet, GroupViewSet, StudentViewSet

router = DefaultRouter()
router.register('buildings', BuildingViewSet, basename='building')
router.register('teachers', TeacherViewSet, basename='teacher')
router.register('groups', GroupViewSet, basename='group')
router.register('students', StudentViewSet, basename='student')

urlpatterns = [
    path('', home, name='home'),            # Home page
    path('api/', include(router.urls)),     # DRF API
    path('api/root/', api_root_view, name='api-root'),  # HTML API Root
]

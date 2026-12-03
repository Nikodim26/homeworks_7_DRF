from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import (CoursesViewSet, LessonViewSet, LessonCreateAPIView, LessonUpdateAPIView, LessonDestroyAPIView,
                    CourseCreateAPIView, CourseDestroyAPIView, CourseUpdateAPIView)

router = DefaultRouter()
router.register('courses', CoursesViewSet, basename='courses')
router.register('lessons', LessonViewSet, basename='lessons')

urlpatterns = [
        path('courses/create/', CourseCreateAPIView.as_view(), name='course-create'),
        path('courses/<int:pk>/update/', CourseUpdateAPIView.as_view(), name='course-update'),
        path('courses/<int:pk>/delete/', CourseDestroyAPIView.as_view(), name='course-delete'),

        path('lessons/create/', LessonCreateAPIView.as_view(), name='lesson-create'),
        path('lessons/<int:pk>/update/', LessonUpdateAPIView.as_view(), name='lesson-update'),
        path('lessons/<int:pk>/delete/', LessonDestroyAPIView.as_view(), name='lesson-delete'),

] + router.urls

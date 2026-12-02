from rest_framework import  viewsets
from rest_framework.generics import CreateAPIView, UpdateAPIView, DestroyAPIView

from users.permissions import IsModerator
from .models import Course, Lesson
from materials.serializers import CourseSerializer, LessonSerializer

#CRUD_Courses
class CoursesViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    permission_classes = (IsModerator,)


class CourseCreateAPIView(CreateAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()

class CourseUpdateAPIView(UpdateAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()

class CourseDestroyAPIView(DestroyAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()


#CRUD_Lessons
class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer

class LessonCreateAPIView(CreateAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()

class LessonUpdateAPIView(UpdateAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()

class LessonDestroyAPIView(DestroyAPIView):
    serializer_class = LessonSerializer
    queryset = Lesson.objects.all()

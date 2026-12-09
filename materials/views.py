from rest_framework import viewsets
from rest_framework.generics import CreateAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.viewsets import ModelViewSet

from .models import Course, Lesson
from materials.serializers import CourseSerializer, LessonSerializer
from .permissions import IsCourseBuyerOrSuperuser


# CRUD_Courses
class CoursesViewSet(ModelViewSet):
    serializer_class = CourseSerializer
    permission_classes = (IsCourseBuyerOrSuperuser,)

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return Course.objects.all()
        return Course.objects.filter(payments__user=user).distinct()


class CourseCreateAPIView(CreateAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    permission_classes = (IsCourseBuyerOrSuperuser,)


class CourseUpdateAPIView(UpdateAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    permission_classes = (IsCourseBuyerOrSuperuser,)


class CourseDestroyAPIView(DestroyAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    permission_classes = (IsCourseBuyerOrSuperuser,)






# CRUD_Lessons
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

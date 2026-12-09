from rest_framework import viewsets
from rest_framework.generics import CreateAPIView, UpdateAPIView, DestroyAPIView

# from users.permissions import IsModerator, IsOwner
from .models import Course, Lesson
from materials.serializers import CourseSerializer, LessonSerializer


# CRUD_Courses
class CoursesViewSet(viewsets.ModelViewSet):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()

    # def get_queryset(self):
    #     user = self.request.user
    #     if user.is_staff or user.groups.filter(name='Модераторы').exists():
    #         return Course.objects.all()
    #     return Course.objects.filter(owner=user)
    #
    # def get_permissions(self):
    #     if self.action == "create":
    #         permission_classes = [~IsModerator]
    #     elif self.action in ("update", "partial_update", "retrieve", "list"):
    #         permission_classes = [IsOwner | IsModerator]
    #     elif self.action == "destroy":
    #         permission_classes = [IsOwner]
    #     else:
    #         permission_classes = []
    #
    #     return [permission() for permission in permission_classes]


class CourseCreateAPIView(CreateAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()

    # def perform_create(self, serializer):
    #     serializer.save(owner=self.request.user)


class CourseUpdateAPIView(UpdateAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    # permission_classes = [IsOwner | IsModerator]


class CourseDestroyAPIView(DestroyAPIView):
    serializer_class = CourseSerializer
    queryset = Course.objects.all()
    # permission_classes = [IsOwner]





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

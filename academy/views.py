from rest_framework import viewsets
from .models import *
from .serializers import *
from django.shortcuts import render
from rest_framework.reverse import reverse

# ----------------------
# ViewSets (API)
# ----------------------
class BuildingViewSet(viewsets.ModelViewSet):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# ----------------------
# HTML шаблон Views
# ----------------------
def home(request):
    buildings = Building.objects.all()
    return render(request, 'academy/home.html', {'buildings': buildings})

def api_root_view(request):
    """
    Кастом HTML API Root view
    """
    context = {
        'buildings_url': reverse('building-list', request=request),
        'teachers_url': reverse('teacher-list', request=request),
        'groups_url': reverse('group-list', request=request),
        'students_url': reverse('student-list', request=request),
    }
    return render(request, 'academy/api_root.html', context)

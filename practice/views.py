from django.http import HttpRequest
from django.shortcuts import render
from .models import tasks_repo

# Create your views here.
def main_page_view(request:HttpRequest):
    sorted_tasks = sorted(tasks_repo.tasks.values(), key=lambda x: x.category)
    return render(request, 'main.html', {'tasks': sorted_tasks})
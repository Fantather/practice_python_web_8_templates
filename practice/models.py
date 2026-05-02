from itertools import count
from django.db import models

get_id = count()

# Create your models here.
class UserTask:
    id:int
    title:str
    time:str
    is_completed:bool
    category:str

    def __init__(self, title:str, time:str, category:str, completed:bool) -> None:
        self.id = next(get_id)
        self.title = title
        self.time = time
        self.category = category
        self.completed = completed


class UserTasksRepository:
    tasks:dict[int, UserTask]

    def __init__(self) -> None:
        self.tasks = {}

    def add(self, task:UserTask) -> None:
        self.tasks[task.id] = task

tasks_repo = UserTasksRepository()
tasks_repo.add(UserTask("DO", "13:34", "Do It", False))
tasks_repo.add(UserTask("NOW", "13:34", "Do It", False))
tasks_repo.add(UserTask("STOP", "13:34", "Don`t do this", False))
tasks_repo.add(UserTask("WAIT", "13:34", "Don`t do this", True))
tasks_repo.add(UserTask("PLASE", "13:34", "Begging", False))
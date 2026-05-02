from random import Random, randint
from django.template.response import TemplateResponse

from django.http import HttpRequest
from django.shortcuts import render

random = Random()

class Person:
    def __init__(self, name, surname, age) -> None:
        self.name = name
        self.surname = surname
        self.age = age

    def __str__(self) -> str:
        return f"""
    <div style="border: 1px solid black>
        <p>Name: {self.name}</p>
        <p>Surname: {self.surname}</p>
        <p>Age: {self.age}</p>
    </div>
    """

def index(request: HttpRequest):
    context = {}
    context['welcome_text'] = "LET ME FREE"
    context['html_tag'] = '<h3 style="color: darkred;> HTML tag </h3>'
    context['script_tag'] = '''
    <script>
        alert("Autoescape off")
    </script>
    '''

    context["int_value"] = 10
    context["float_value"] = 10.3423
    context["bool_value"] = False

    context["list"] = ["One", "One", "One", "One"]
    context["dict"] = {"key1": "value1"}
    context["object"] = Person('William', 'Butcher', 30)
    context["random"] = random.randint(-2, 11)
    context['empty_list'] = []

    return render(request, "index.html", context)

def text_format(request:HttpRequest):
    return TemplateResponse(request, 'text_format.html', {
        'list': [i for i in range(0, 10)],
        'dict': dict()
        })
from django.urls import path

from core import views


urlpatterns = [
    path('', views.index, name='start_page'),
    path('text_format/', views.text_format, name="text_format")
]
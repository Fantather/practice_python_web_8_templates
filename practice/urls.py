from django.urls import path

from practice import views


urlpatterns = [
    path('', views.main_page_view, name='main_page')
]


from django.urls import path
from Cadastro_de_users import views


urlpatterns = [
    path('', views.home, name="home"),
]

from django.urls import path
from .views import home, gerenciar, deletar_conta, update_categoria


urlpatterns = [
    path('home/', home, name='home'),
    path('gerenciar/', gerenciar, name='gerenciar'),
    path('deletar/<int:id>/', deletar_conta, name='deletar_conta'),
    path('update_categoria/<int:id>/',
         update_categoria, name='update_categoria')
]

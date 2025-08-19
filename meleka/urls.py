from sys import path_hooks
from django.urls import path

from meleka.views import index, ola

urlpatterns = [
    path('index', index, name='index'),
   path('ola', ola, name='ola'),

]
 
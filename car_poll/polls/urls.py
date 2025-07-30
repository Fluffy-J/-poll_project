from django.urls import path

from . import views 

app_nmae = 'polls'
urlpatterns = [
    path('', views.index, name='index')
]


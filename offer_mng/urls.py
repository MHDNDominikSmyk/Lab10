from django.urls import path
from . import views

app_name = 'offer_mng'

urlpatterns = [
    path('', views.index, name='index'),
    path('categ-lst', views.categ_list, name='categ_list'),
    path('course-lst', views.course_list, name='course_list'),
    path('categ-add', views.categ_add, name='categ_add'),
    path('course-add', views.course_add, name='course_add'),
]

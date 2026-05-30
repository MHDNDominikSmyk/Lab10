from django.urls import path
from . import views

app_name = 'offer_public'

urlpatterns = [
    path('', views.categories, name='categories'),
    path('<int:kateg_id>/', views.courses, name='courses'),
    path('<int:kateg_id>/<int:pk>/', views.course_detail, name='course_detail'),
]

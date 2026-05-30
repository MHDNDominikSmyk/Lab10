from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
import offer_public.views as api_views
from accounts.views import register_view

urlpatterns = [
    path('', RedirectView.as_view(url='/offer/')),
    path('admin/', admin.site.urls),

    # Aplikacje
    path('offer-mng/', include('offer_mng.urls')),
    path('offer/', include('offer_public.urls')),
    path('register', register_view, name='register'),
    path('accounts/', include('accounts.urls')),

    # API Endpoints
    path('formTemplates', api_views.api_form_templates, name='api_form_templates'),
    path('messageTemplates', api_views.api_message_templates, name='api_message_templates'),
    path('categories', api_views.api_categories, name='api_categories'),
    path('courses', api_views.api_courses, name='api_courses'),
    path('registers', api_views.api_registers, name='api_registers'),
    path('api/register', api_views.api_register, name='api_register'),
    path('api/register/<int:pk>', api_views.api_register_detail, name='api_register_detail'),
]

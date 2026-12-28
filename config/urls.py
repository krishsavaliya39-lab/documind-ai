from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from accounts import views
from documents.views import upload, delete
from chat.views import ask, document_file

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('documents/', upload, name='upload'),
    path('documents/<int:pk>/delete/', delete, name='delete'),
    path('ask/', ask, name='ask'),
    path('file/<int:pk>/', document_file, name='file'),
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
]

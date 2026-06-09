"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from animal.views import AnimalListAPIView, AnimalCreateAPIView, AnimalUpdateAPIView, AnimalRetrieveAPIView, \
    AnimalDestroyAPIView, CategoryListAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/',AnimalListAPIView.as_view()),
    path('api/v1/create/',AnimalCreateAPIView.as_view()),
    path('api/v1/update/<int:pk>/',AnimalUpdateAPIView.as_view()),
    path('api/v1/retrieve/<int:pk>/',AnimalRetrieveAPIView.as_view()),
    path('api/v1/destroy/<int:pk>/',AnimalDestroyAPIView.as_view()),

    # category crud
    path('api/v1/cat/',CategoryListAPIView.as_view())
]

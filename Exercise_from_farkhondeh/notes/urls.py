"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path , include
from notes.views import NotesListView_cbv, NotesListView_fbv, NotesDetailView_cbv,NotesDetailtView_fbv

import blog
from blog.views import index

urlpatterns = [

    path('cbv', NotesListView_cbv.as_view(), name='list_cbv'),
    path('cbv/<pk>', NotesDetailView_cbv.as_view(), name='detail_cbv'),
    path('fbv', NotesListView_fbv,name='list_fbv'),
    path('fbv/<int:pk>', NotesDetailtView_fbv,name='detail_fbv'),
]

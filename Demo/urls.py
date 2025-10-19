"""
URL configuration for Demo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from inventorysystem import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.get_started, name='get_started'),
    path('login', views.login_page, name='login'),
    path('home',views.home,name="home"),
    path('add',views.add,name="add"),
    path('sale', views.sale, name="sale"),
    path('view', views.view_products, name='view_products'),
    path('purchase', views.purchase, name='purchase'),
    path('report', views.report, name='report'),


]

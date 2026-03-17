"""
URL configuration for academy project.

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
from isonapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.fnhome),
    path("about",views.fnabout),
    path("gallery",views.fngallery),
    path("contact",views.fncontact),
    path("courses",views.fncourses),
    path("autocad",views.fnautocad),
    path("revit",views.fnrevit),
    path("arcdes",views.fnarcdesign),
    path("diparc",views.fndiparc),
    path("buss",views.fnbuss),
    path("aiml",views.fnaiml),
    path("bim",views.fnbim_ai),
    path("analy",views.fndataanyl),
    path("datasci",views.fndatasci),
    path("digi_market",views.fndigi_mark),
    path("fullstack",views.fndfullsta_py),
    path("hr",views.fnhumreso),
    path("office",views.fnoffauto),
    path("product_des",views.fnprodesi),
    path("primavera",views.fnproj_prime),
    path("struct",views.fnstruct_des),
]

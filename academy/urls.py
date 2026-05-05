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
# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path("",views.fnhome),
#     path("about",views.fnabout),
#     path("gallery",views.fngallery),
#     path("contact",views.fncontact),
#     path("courses",views.fncourses),
#     path("autocad",views.fnautocad),
#     path("revit",views.fnrevit),
#     path("arcdes",views.fnarcdesign),
#     path("diparc",views.fndiparc),
#     path("buss",views.fnbuss),
#     path("aiml",views.fnaiml),
#     path("bim",views.fnbim_ai),
#     path("analy",views.fndataanyl),
#     path("datasci",views.fndatasci),
#     path("digi_market",views.fndigi_mark),
#     path("fullstack",views.fndfullsta_py),
#     path("hr",views.fnhumreso),
#     path("office",views.fnoffauto),
#     path("product_des",views.fnprodesi),
#     path("primavera",views.fnproj_prime),
#     path("struct",views.fnstruct_des),
# ]
urlpatterns = [
    path('admin/', admin.site.urls),

    path("", views.fnhome, name="home"),
    path("about", views.fnabout, name="about"),
    path("gallery", views.fngallery, name="gallery"),
    path("contact", views.fncontact, name="contact"),
    path("courses", views.fncourses, name="courses"),

    path("autocad", views.fnautocad, name="autocad"),
    path("revit", views.fnrevit, name="revit"),
    path("arcdes", views.fnarcdesign, name="arcdes"),
    path("diparc", views.fndiparc, name="diparc"),
    path("buss", views.fnbuss, name="buss"),

    path("aiml", views.fnaiml, name="aiml"),
    path("bim", views.fnbim_ai, name="bim"),
    path("analy", views.fndataanyl, name="analy"),
    path("datasci", views.fndatasci, name="datasci"),
    path("digi_market", views.fndigi_mark, name="digi_market"),

    path("fullstack", views.fndfullsta_py, name="fullstack"),
    path("hr", views.fnhumreso, name="hr"),
    path("office", views.fnoffauto, name="office"),
    path("product_des", views.fnprodesi, name="product_des"),
    path("primavera", views.fnproj_prime, name="primavera"),
    path("struct", views.fnstruct_des, name="struct"),
]


from django.contrib.sitemaps.views import sitemap
from .sitemaps import StaticViewSitemap

sitemaps = {
    'static': StaticViewSitemap,
}

urlpatterns += [
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}),
]

from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.index, name="home"),
    path("index.html", views.index, name="index"),
    path("portfolio-details.html", views.portfolio_details, name="portfolio_details"),
]
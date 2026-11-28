from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("blog/", views.blog, name="blog"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    path("api/portfolio/", views.portfolio_api, name="portfolio_api"),
    path("api/projects/", views.projects_api, name="projects_api"),
    path("api/projects/<slug:slug>/", views.project_api, name="project_api"),
    path("api/contact/", views.contact_api, name="contact_api"),
    path("api/newsletter/", views.newsletter_api, name="newsletter_api"),
    path("robots.txt", views.robots, name="robots"),
    path("sitemap.xml", views.sitemap, name="sitemap"),
]

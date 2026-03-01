from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('contact/', views.contact, name='contact'),
    path("admin_login",views.admin_login, name="admin_login"),
    path("admin_base", views.admin_dashboard, name="admin_dashboard"),

    path("skills/", views.skill_list, name="skill_list"),
    path("skills/add/", views.skill_add, name="skill_add"),
    path("skills/edit/<int:id>/", views.skill_edit, name="skill_edit"),
    path("skills/delete/<int:id>/", views.skill_delete, name="skill_delete"),

    path("hobbies/", views.hobby_list, name="hobby_list"),
    path("hobbies/add/", views.hobby_add, name="hobby_add"),
    path("hobbies/edit/<int:id>/", views.hobby_edit, name="hobby_edit"),
    path("hobbies/delete/<int:id>/", views.hobby_delete, name="hobby_delete"),

    path("portfolio_list/", views.portfolio_list, name="portfolio_list"),
    path("portfolio/add/", views.portfolio_add, name="portfolio_add"),
    path("portfolio/edit/<int:id>/", views.portfolio_edit, name="portfolio_edit"),
    path("portfolio/delete/<int:id>/", views.portfolio_delete, name="portfolio_delete"),

    path("messages/", views.message_list, name="message_list"),
    path("portfolio/<int:id>/", views.portfolio_detail, name="portfolio_detail"),
]

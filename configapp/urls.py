from .views import *
from django.urls import path

urlpatterns = [
    path('' , index , name='home'),
    path('login/' , user_login , name='login'),
    path('admin-panel/', admin_panel, name='admin_panel'),

    path('edit_home_about' , edit_home_about , name='edit_home_about'),

    path('edit-skills/', edit_skills, name='edit_skills'),
    path('edit-skill/<int:pk>/', edit_skill, name='edit_skill'),
    path('delete-skill/<int:pk>/', delete_skill, name='delete_skill'),

    path('experiences/', edit_experiences, name='edit_experiences'),
    path('experiences/<int:pk>/edit/', edit_experience, name='edit_experience'),
    path('experiences/<int:pk>/delete/', delete_experience, name='delete_experience'),
    path('experiences/list/', experiences_list, name='experiences_list'),

    path('edit_portfoli/', edit_portfoli, name='edit_portfoli'),

    path('edit_services/',edit_services , name='edit_services'),

    path('edit_contact' , edit_contact , name='edit_contact'),

    path('contact/submit/', contact_submit, name='contact_submit'),
    path('portfolio/<int:pk>/', portfolio_detail, name='portfolio_detail'),

    path("download-resume/", download_resume, name="download_resume"),

]


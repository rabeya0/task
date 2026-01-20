

from django.urls import path
from app.views import*

urlpatterns = [

    path('', home, name='home'),
    path('log_inpage/', log_inpage, name='log_inpage'),
    path('sign_uppage/', sign_uppage, name='sign_uppage'),
    path('log_outpage/', log_outpage, name='log_outpage'),
    path('change_password/', change_password, name='change_password'),
    path('joblist', joblist, name='joblist'),
    path('addjob/', addjob, name='addjob'),
    path('edit_job/<int:id>/', edit_job, name='edit_job'),
    path('delete_job/<int:id>/', delete_job, name='delete_job'),

]

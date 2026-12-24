
from django.urls import path
from .views import *
from . import batch

urlpatterns = [
    path('', home_page, name='home'),
    path('about/', about_page, name='about'),
    path('regin/', user_registration, name='regin'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('process/', batch.process_image, name='process_image'),
    path('api', api, name='api'),
]





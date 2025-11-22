from django.contrib import admin
from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import *


router = DefaultRouter(trailing_slash=False)
router.register('register', RegistrationView, basename='register')
router.register('login', LoginView, basename='login')
urlpatterns = router.urls

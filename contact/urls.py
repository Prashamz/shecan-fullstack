from django.urls import path
from .views import home
# Create your views here.
urlpatterns = [
    path('', home, name='home'),
]

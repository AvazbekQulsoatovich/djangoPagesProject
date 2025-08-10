from django.urls import path
from .views import HomePageView, AboutPageView, FooPageView

urlpatterns = [
    path('foo/', FooPageView.as_view(), name = 'foo'),
    path('about/', AboutPageView.as_view(), name = 'about'),
    path('', HomePageView.as_view(), name = 'home')
    
]
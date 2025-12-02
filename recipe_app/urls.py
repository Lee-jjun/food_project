from django.urls import path
from .views import RecommendView, index

urlpatterns = [
    path('', index, name='home'),
    path('recommend/', RecommendView.as_view(), name='recommend')
]
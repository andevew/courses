from django.urls import path
from .views import  ScriptDetail, ScriptList

urlpatterns = [
    path('', ScriptList.as_view(), name='script-list'),
    path('<int:pk>/', ScriptDetail.as_view(), name='script-detail'),
]

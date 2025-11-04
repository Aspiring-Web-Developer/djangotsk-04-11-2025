from django.urls import path
from .views import *

urlpatterns=[
    path("Book/",Book_Api.as_view()),
    path("Edit/<int:Book_id>/",Book_Edit_Delete.as_view())
]
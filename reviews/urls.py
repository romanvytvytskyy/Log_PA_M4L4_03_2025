from django.urls import path
from . import views

urlpatterns = [
    path(
         '', 
         views.review_list, 
         name="review_list"
        ),
    path(
        'add/',
        views.add_review,
        name='add_review'
    ),
    path(
        'register/',
        views.SignUpView.as_view(),
        name='register'
    ),
]

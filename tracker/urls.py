from django.urls import path

from . import views

urlpatterns = [

    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'bugs/',
        views.bug_list,
        name='bug_list'
    ),

    path(
        'bugs/create/',
        views.create_bug,
        name='create_bug'
    ),

    path(
        'bugs/<int:pk>/',
        views.bug_detail,
        name='bug_detail'
    ),

    path(
        'bugs/edit/<int:pk>/',
        views.edit_bug,
        name='edit_bug'
    ),
    path(
    'bugs/delete/<int:pk>/',
    views.delete_bug,
    name='delete_bug'
    ),
]
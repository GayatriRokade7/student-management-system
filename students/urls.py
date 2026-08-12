from django.urls import path
from . import views

urlpatterns = [

    # Student List
    path(
        '',
        views.student_list,
        name='student_list'
    ),

    # Add Student
    path(
        'student/add/',
        views.student_add,
        name='student_add'
    ),

    # Edit Student
    path(
        'student/edit/<int:id>/',
        views.student_edit,
        name='student_edit'
    ),

    # Delete Student
    path(
        'student/delete/<int:id>/',
        views.student_delete,
        name='student_delete'
    ),

]
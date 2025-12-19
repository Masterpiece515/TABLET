from django.urls import path
from . import views
from users.views import logout_view

urlpatterns = [
    path('role-redirect/', views.RoleBasedRedirectView.as_view(), name='role_redirect'),
    path('my-grades/', views.StudentGradesView.as_view(), name='student_grades'),
    path('parents/', views.ParentListView.as_view(), name='parents_list'),
    path('parent/<int:pk>/', views.ParentDetailView.as_view(), name='parent_detail'),
    path('parent/add/', views.ParentCreateView.as_view(), name='parent_add'),
    path('parent/<int:pk>/edit/', views.ParentUpdateView.as_view(), name='parent_edit'),
    path('parent/<int:pk>/delete/', views.ParentDeleteView.as_view(), name='parent_delete'),
    path('parent-dashboard/', views.ParentDashboardView.as_view(), name='parent_dashboard'),
    path('', views.home, name='dashboard'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('logout/', logout_view, name='logout'),
    path('students/', views.StudentListView.as_view(), name='students_list'),
    path('students/add/', views.StudentCreateView.as_view(), name='add_student'),
    path('students/edit/<int:id>/', views.StudentUpdateView.as_view(), name='edit_student'),
    path('students/detail/<int:id>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('students/delete/<int:id>/', views.StudentDeleteView.as_view(), name='delete_student'),
    path('teachers/', views.TeacherListView.as_view(), name='teachers_list'),
    path('teacher/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher_detail'),
    path('teacher/add/', views.TeacherCreateView.as_view(), name='teacher_add'),
    path('teacher/<int:pk>/edit/', views.TeacherUpdateView.as_view(), name='teacher_edit'),
    path('teacher/<int:pk>/delete/', views.TeacherDeleteView.as_view(), name='teacher_delete'),
    path('groups/', views.GroupListView.as_view(), name='groups_list'),
    path('groups/add/', views.GroupCreateView.as_view(), name='add_group'),
    path('groups/edit/<int:id>/', views.GroupUpdateView.as_view(), name='edit_group'),
    path('groups/detail/<int:id>/', views.GroupDetailView.as_view(), name='group_detail'),
    path('groups/delete/<int:id>/', views.GroupDeleteView.as_view(), name='delete_group'),
    path('subjects/', views.SubjectListView.as_view(), name='subjects_list'),
    path('subject/<int:pk>/', views.SubjectDetailView.as_view(), name='subject_detail'),
    path('subject/add/', views.SubjectCreateView.as_view(), name='subject_add'),
    path('subject/<int:pk>/edit/', views.SubjectUpdateView.as_view(), name='subject_edit'),
    path('subject/<int:pk>/delete/', views.SubjectDeleteView.as_view(), name='subject_delete'),
    path('schedule/', views.ScheduleView.as_view(), name='schedule_main'),
    path('schedule/add/', views.ScheduleCreateView.as_view(), name='schedule_add'),
    path('schedule/<int:pk>/edit/', views.ScheduleUpdateView.as_view(), name='schedule_edit'),
    path('schedule/<int:pk>/delete/', views.ScheduleDeleteView.as_view(), name='schedule_delete'),
    path('grades/', views.GradesListView.as_view(), name='grades_list'),
    path('my-subjects/', views.TeacherSubjectListView.as_view(), name='teacher_subjects'),
    path('subject/<int:subject_id>/groups/', views.GroupListViewForSubject.as_view(), name='groups_for_subject'),
    path('subject/<int:subject_id>/group/<int:group_id>/journal/', views.JournalView.as_view(), name='journal'),
    path('grade/<int:grade_id>/edit/', views.GradeUpdateView.as_view(), name='grade_edit'),
    path('grade/<int:grade_id>/delete/', views.GradeDeleteView.as_view(), name='grade_delete'),
]





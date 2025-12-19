from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView, RedirectView
from django.views import View
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from users.forms import CustomUserCreationForm
from .models import Student, Group, Teacher, Subject, Grade, Parent, Schedule
from .forms import StudentForm, GroupForm, TeacherForm, SubjectForm, GradeForm, ParentForm, ScheduleForm
from .mixins import TeacherRequiredMixin, DeanRequiredMixin, ParentRequiredMixin, StudentRequiredMixin, StudentOrTeacherRequiredMixin
from collections import OrderedDict


def home(request):
    return render(request, 'index.html')


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


class StudentListView(DeanRequiredMixin, ListView):
    model = Student
    template_name = 'students/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class StudentCreateView(DeanRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/add.html'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно создан!")
        return super().form_valid(form)


class StudentUpdateView(DeanRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class StudentDetailView(StudentOrTeacherRequiredMixin, DetailView):
    model = Student
    template_name = 'students/detail.html'
    context_object_name = 'student'
    pk_url_kwarg = 'id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.Group:
            context['group_name'] = self.object.Group.name
        else:
            context['group_name'] = 'Не назначена'
        return context


class StudentDeleteView(DeanRequiredMixin, DeleteView):
    model = Student
    template_name = 'students/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def delete(self, request, *args, **kwargs):
        student = self.get_object()
        student_name = str(student)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Студент '{student_name}' успешно удален!")
        return response


class TeacherListView(DeanRequiredMixin, ListView):
    model = Teacher
    template_name = 'teachers/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class TeacherDetailView(DeanRequiredMixin, DetailView):
    model = Teacher
    template_name = 'teachers/detail.html'
    context_object_name = 'teacher'
    pk_url_kwarg = 'pk'


class TeacherCreateView(DeanRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class TeacherUpdateView(DeanRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class TeacherDeleteView(DeanRequiredMixin, DeleteView):
    model = Teacher
    template_name = 'teachers/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def delete(self, request, *args, **kwargs):
        teacher = self.get_object()
        teacher_name = str(teacher)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Преподаватель '{teacher_name}' успешно удален!")
        return response


class GroupListView(DeanRequiredMixin, ListView):
    model = Group
    template_name = 'groups/list.html'
    context_object_name = 'objects'


class GroupCreateView(DeanRequiredMixin, CreateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/add.html'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно создана!")
        return super().form_valid(form)


class GroupUpdateView(DeanRequiredMixin, UpdateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно обновлена!")
        return super().form_valid(form)


class GroupDetailView(TeacherRequiredMixin, DetailView):
    model = Group
    template_name = 'groups/detail.html'
    context_object_name = 'group'
    pk_url_kwarg = 'id'


class GroupDeleteView(DeanRequiredMixin, DeleteView):
    model = Group
    template_name = 'groups/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def delete(self, request, *args, **kwargs):
        group = self.get_object()
        group_name = group.name
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Группа '{group_name}' успешно удалена!")
        return response


class SubjectListView(DeanRequiredMixin, ListView):
    model = Subject
    template_name = 'subjects/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('title')


class SubjectDetailView(DeanRequiredMixin, DetailView):
    model = Subject
    template_name = 'subjects/detail.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teachers'] = self.object.teachers.all()
        return context


class SubjectCreateView(DeanRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно создан!")
        return super().form_valid(form)


class SubjectUpdateView(DeanRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно обновлен!")
        return super().form_valid(form)


class SubjectDeleteView(DeanRequiredMixin, DeleteView):
    model = Subject
    template_name = 'subjects/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def delete(self, request, *args, **kwargs):
        subject = self.get_object()
        subject_title = subject.title
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Предмет '{subject_title}' успешно удален!")
        return response


class ScheduleView(DeanRequiredMixin, ListView):
    model = Schedule
    template_name = 'schedule/main.html'
    context_object_name = 'schedules'

    def get_queryset(self):
        return Schedule.objects.select_related('group', 'subject', 'teacher', 'teacher__user').order_by('day_of_week', 'lesson_number')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['days'] = Schedule.DayOfWeek.choices
        return context


class GradesListView(DeanRequiredMixin, ListView):
    model = Grade
    template_name = 'grades/list.html'
    context_object_name = 'grades'

    def get_queryset(self):
        return Grade.objects.select_related('student', 'subject', 'student__user').order_by('-date')


class ScheduleCreateView(DeanRequiredMixin, CreateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание для группы '{form.instance.group.name}' успешно создано!")
        return super().form_valid(form)


class ScheduleUpdateView(DeanRequiredMixin, UpdateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание успешно обновлено!")
        return super().form_valid(form)


class ScheduleDeleteView(DeanRequiredMixin, DeleteView):
    model = Schedule
    template_name = 'schedule/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def delete(self, request, *args, **kwargs):
        schedule = self.get_object()
        schedule_info = str(schedule)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Расписание '{schedule_info}' успешно удалено!")
        return response


class TeacherSubjectListView(TeacherRequiredMixin, ListView):
    template_name = 'www/teacher_subject_list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        try:
            teacher = self.request.user.teacher
            return teacher.subjects.all().order_by('title')
        except Teacher.DoesNotExist:
            return Subject.objects.none()


class GroupListViewForSubject(TeacherRequiredMixin, DetailView):
    model = Subject
    template_name = 'www/group_list_for_subject.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'subject_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subject = self.get_object()
        context['groups'] = subject.groups.all().order_by('name')
        return context


class JournalView(TeacherRequiredMixin, View):
    template_name = 'www/journal.html'

    def get(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        students = Student.objects.filter(Group=group).order_by('user__last_name')

        journal_data = []
        for student in students:
            grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
            journal_data.append({
                'student': student,
                'grades': grades
            })

        form = GradeForm(group=group)

        context = {
            'subject': subject,
            'group': group,
            'journal_data': journal_data,
            'form': form
        }
        return render(request, self.template_name, context)

    def post(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        
        form = GradeForm(request.POST, group=group)
        
        if form.is_valid():
            grade = form.save(commit=False)
            grade.subject = subject
            grade.save()
            messages.success(request, f"Оценка '{grade.value}' для студента {grade.student} успешно добавлена.")
        else:
            students = Student.objects.filter(Group=group).order_by('user__last_name')
            journal_data = []
            for student in students:
                grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
                journal_data.append({
                    'student': student,
                    'grades': grades
                })
            context = {
                'subject': subject,
                'group': group,
                'journal_data': journal_data,
                'form': form
            }
            messages.error(request, "Ошибка при добавлении оценки. Проверьте данные.")
            return render(request, self.template_name, context)

        return redirect('journal', subject_id=subject_id, group_id=group_id)


class GradeUpdateView(TeacherRequiredMixin, UpdateView):
    model = Grade
    fields = ['value']
    template_name = 'www/grade_form.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def form_valid(self, form):
        messages.success(self.request, "Оценка успешно обновлена.")
        return super().form_valid(form)


class GradeDeleteView(TeacherRequiredMixin, DeleteView):
    model = Grade
    template_name = 'www/grade_confirm_delete.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def delete(self, request, *args, **kwargs):
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, "Оценка успешно удалена.")
        return response


class StudentGradesView(StudentRequiredMixin, TemplateView):
    template_name = 'www/student_grades.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            student = self.request.user.student
        except Student.DoesNotExist:
            student = None
        
        if student:
            grades = student.grades.select_related('subject').order_by('subject__title', '-date')
            
            grades_by_subject = OrderedDict()
            
            for grade in grades:
                subject_title = grade.subject.title
                if subject_title not in grades_by_subject:
                    grades_by_subject[subject_title] = []
                grades_by_subject[subject_title].append(grade)
            
            context['student'] = student
            context['grades_by_subject'] = grades_by_subject
        
        return context


class ParentListView(DeanRequiredMixin, ListView):
    model = Parent
    template_name = 'parents/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class ParentDetailView(DeanRequiredMixin, DetailView):
    model = Parent
    template_name = 'parents/detail.html'
    context_object_name = 'parent'
    pk_url_kwarg = 'pk'


class ParentCreateView(DeanRequiredMixin, CreateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class ParentUpdateView(DeanRequiredMixin, UpdateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class ParentDeleteView(DeanRequiredMixin, DeleteView):
    model = Parent
    template_name = 'parents/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def delete(self, request, *args, **kwargs):
        parent = self.get_object()
        parent_name = str(parent)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Родитель '{parent_name}' успешно удален!")
        return response


class ParentDashboardView(ParentRequiredMixin, TemplateView):
    template_name = 'www/parent_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Получаем текущего пользователя
        try:
            parent = self.request.user.parent
        except Parent.DoesNotExist:
            parent = None
        
        if parent:
            children = parent.children.all()
            
            children_data = []
            
            for child in children:
                grades = child.grades.select_related('subject').order_by('subject__title', '-date')
                
                grades_by_subject = OrderedDict()
                
                for grade in grades:
                    subject_title = grade.subject.title
                    if subject_title not in grades_by_subject:
                        grades_by_subject[subject_title] = []
                    grades_by_subject[subject_title].append(grade)
                
                children_data.append({
                    'student': child,
                    'grades_by_subject': grades_by_subject
                })
            
            context['parent'] = parent
            context['children_data'] = children_data
        
        return context


class RoleBasedRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        from users.models import CustomUser
        
        if self.request.user.role == CustomUser.Role.STUDENT:
            return reverse('student_grades')
        elif self.request.user.role == CustomUser.Role.TEACHER:
            return reverse('teacher_subjects')
        elif self.request.user.role == CustomUser.Role.PARENT:
            return reverse('parent_dashboard')
        else:
            return reverse('groups_list')



from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from users.forms import CustomUserCreationForm
from .models import Student, Group, Teacher, Subject, Grade, Parent, Schedule
from .forms import StudentForm, GroupForm, TeacherForm, SubjectForm, GradeForm, ParentForm, ScheduleForm
from .mixins import TeacherRequiredMixin, DeanRequiredMixin, ParentRequiredMixin, StudentRequiredMixin, StudentOrTeacherRequiredMixin
from collections import OrderedDict


def home(request):
    return render(request, 'index.html')


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


class StudentListView(DeanRequiredMixin, ListView):
    model = Student
    template_name = 'students/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class StudentCreateView(DeanRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/add.html'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно создан!")
        return super().form_valid(form)


class StudentUpdateView(DeanRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class StudentDetailView(StudentOrTeacherRequiredMixin, DetailView):
    model = Student
    template_name = 'students/detail.html'
    context_object_name = 'student'
    pk_url_kwarg = 'id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.Group:
            context['group_name'] = self.object.Group.name
        else:
            context['group_name'] = 'Не назначена'
        return context


class StudentDeleteView(DeanRequiredMixin, DeleteView):
    model = Student
    template_name = 'students/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def delete(self, request, *args, **kwargs):
        student = self.get_object()
        student_name = str(student)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Студент '{student_name}' успешно удален!")
        return response


class TeacherListView(DeanRequiredMixin, ListView):
    model = Teacher
    template_name = 'teachers/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class TeacherDetailView(DeanRequiredMixin, DetailView):
    model = Teacher
    template_name = 'teachers/detail.html'
    context_object_name = 'teacher'
    pk_url_kwarg = 'pk'


class TeacherCreateView(DeanRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class TeacherUpdateView(DeanRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class TeacherDeleteView(DeanRequiredMixin, DeleteView):
    model = Teacher
    template_name = 'teachers/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def delete(self, request, *args, **kwargs):
        teacher = self.get_object()
        teacher_name = str(teacher)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Преподаватель '{teacher_name}' успешно удален!")
        return response


class GroupListView(DeanRequiredMixin, ListView):
    model = Group
    template_name = 'groups/list.html'
    context_object_name = 'objects'


class GroupCreateView(DeanRequiredMixin, CreateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/add.html'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно создана!")
        return super().form_valid(form)


class GroupUpdateView(DeanRequiredMixin, UpdateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно обновлена!")
        return super().form_valid(form)


class GroupDetailView(TeacherRequiredMixin, DetailView):
    model = Group
    template_name = 'groups/detail.html'
    context_object_name = 'group'
    pk_url_kwarg = 'id'


class GroupDeleteView(DeanRequiredMixin, DeleteView):
    model = Group
    template_name = 'groups/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def delete(self, request, *args, **kwargs):
        group = self.get_object()
        group_name = group.name
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Группа '{group_name}' успешно удалена!")
        return response


class SubjectListView(DeanRequiredMixin, ListView):
    model = Subject
    template_name = 'subjects/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('title')


class SubjectDetailView(DeanRequiredMixin, DetailView):
    model = Subject
    template_name = 'subjects/detail.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teachers'] = self.object.teachers.all()
        return context


class SubjectCreateView(DeanRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно создан!")
        return super().form_valid(form)


class SubjectUpdateView(DeanRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно обновлен!")
        return super().form_valid(form)


class SubjectDeleteView(DeanRequiredMixin, DeleteView):
    model = Subject
    template_name = 'subjects/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def delete(self, request, *args, **kwargs):
        subject = self.get_object()
        subject_title = subject.title
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Предмет '{subject_title}' успешно удален!")
        return response


class ScheduleView(DeanRequiredMixin, ListView):
    model = Schedule
    template_name = 'schedule/main.html'
    context_object_name = 'schedules'

    def get_queryset(self):
        return Schedule.objects.select_related('group', 'subject', 'teacher', 'teacher__user').order_by('day_of_week', 'lesson_number')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['days'] = Schedule.DayOfWeek.choices
        return context


class GradesListView(DeanRequiredMixin, ListView):
    model = Grade
    template_name = 'grades/list.html'
    context_object_name = 'grades'

    def get_queryset(self):
        return Grade.objects.select_related('student', 'subject', 'student__user').order_by('-date')


class ScheduleCreateView(DeanRequiredMixin, CreateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание для группы '{form.instance.group.name}' успешно создано!")
        return super().form_valid(form)


class ScheduleUpdateView(DeanRequiredMixin, UpdateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание успешно обновлено!")
        return super().form_valid(form)


class ScheduleDeleteView(DeanRequiredMixin, DeleteView):
    model = Schedule
    template_name = 'schedule/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def delete(self, request, *args, **kwargs):
        schedule = self.get_object()
        schedule_info = str(schedule)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Расписание '{schedule_info}' успешно удалено!")
        return response


class TeacherSubjectListView(TeacherRequiredMixin, ListView):
    template_name = 'www/teacher_subject_list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        try:
            teacher = self.request.user.teacher
            return teacher.subjects.all().order_by('title')
        except Teacher.DoesNotExist:
            return Subject.objects.none()


class GroupListViewForSubject(TeacherRequiredMixin, DetailView):
    model = Subject
    template_name = 'www/group_list_for_subject.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'subject_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subject = self.get_object()
        context['groups'] = subject.groups.all().order_by('name')
        return context


class JournalView(TeacherRequiredMixin, View):
    template_name = 'www/journal.html'

    def get(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        students = Student.objects.filter(Group=group).order_by('user__last_name')

        journal_data = []
        for student in students:
            grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
            journal_data.append({
                'student': student,
                'grades': grades
            })

        form = GradeForm(group=group)

        context = {
            'subject': subject,
            'group': group,
            'journal_data': journal_data,
            'form': form
        }
        return render(request, self.template_name, context)

    def post(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        
        form = GradeForm(request.POST, group=group)
        
        if form.is_valid():
            grade = form.save(commit=False)
            grade.subject = subject
            grade.save()
            messages.success(request, f"Оценка '{grade.value}' для студента {grade.student} успешно добавлена.")
        else:
            students = Student.objects.filter(Group=group).order_by('user__last_name')
            journal_data = []
            for student in students:
                grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
                journal_data.append({
                    'student': student,
                    'grades': grades
                })
            context = {
                'subject': subject,
                'group': group,
                'journal_data': journal_data,
                'form': form
            }
            messages.error(request, "Ошибка при добавлении оценки. Проверьте данные.")
            return render(request, self.template_name, context)

        return redirect('journal', subject_id=subject_id, group_id=group_id)


class GradeUpdateView(TeacherRequiredMixin, UpdateView):
    model = Grade
    fields = ['value']
    template_name = 'www/grade_form.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def form_valid(self, form):
        messages.success(self.request, "Оценка успешно обновлена.")
        return super().form_valid(form)


class GradeDeleteView(TeacherRequiredMixin, DeleteView):
    model = Grade
    template_name = 'www/grade_confirm_delete.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def delete(self, request, *args, **kwargs):
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, "Оценка успешно удалена.")
        return response


class StudentGradesView(StudentRequiredMixin, TemplateView):
    template_name = 'www/student_grades.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            student = self.request.user.student
        except Student.DoesNotExist:
            student = None
        
        if student:
            grades = student.grades.select_related('subject').order_by('subject__title', '-date')
            
            grades_by_subject = OrderedDict()
            
            for grade in grades:
                subject_title = grade.subject.title
                if subject_title not in grades_by_subject:
                    grades_by_subject[subject_title] = []
                grades_by_subject[subject_title].append(grade)
            
            context['student'] = student
            context['grades_by_subject'] = grades_by_subject
        
        return context


class ParentListView(DeanRequiredMixin, ListView):
    model = Parent
    template_name = 'parents/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class ParentDetailView(DeanRequiredMixin, DetailView):
    model = Parent
    template_name = 'parents/detail.html'
    context_object_name = 'parent'
    pk_url_kwarg = 'pk'


class ParentCreateView(DeanRequiredMixin, CreateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class ParentUpdateView(DeanRequiredMixin, UpdateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class ParentDeleteView(DeanRequiredMixin, DeleteView):
    model = Parent
    template_name = 'parents/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def delete(self, request, *args, **kwargs):
        parent = self.get_object()
        parent_name = str(parent)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Родитель '{parent_name}' успешно удален!")
        return response


class ParentDashboardView(ParentRequiredMixin, TemplateView):
    template_name = 'www/parent_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Получаем текущего пользователя
        try:
            parent = self.request.user.parent
        except Parent.DoesNotExist:
            parent = None
        
        if parent:
            children = parent.children.all()
            
            children_data = []
            
            for child in children:
                grades = child.grades.select_related('subject').order_by('subject__title', '-date')
                
                grades_by_subject = OrderedDict()
                
                for grade in grades:
                    subject_title = grade.subject.title
                    if subject_title not in grades_by_subject:
                        grades_by_subject[subject_title] = []
                    grades_by_subject[subject_title].append(grade)
                
                children_data.append({
                    'student': child,
                    'grades_by_subject': grades_by_subject
                })
            
            context['parent'] = parent
            context['children_data'] = children_data
        
        return context


class RoleBasedRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        from users.models import CustomUser
        
        if self.request.user.role == CustomUser.Role.STUDENT:
            return reverse('student_grades')
        elif self.request.user.role == CustomUser.Role.TEACHER:
            return reverse('teacher_subjects')
        elif self.request.user.role == CustomUser.Role.PARENT:
            return reverse('parent_dashboard')
        else:
            return reverse('groups_list')



from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from users.forms import CustomUserCreationForm
from .models import Student, Group, Teacher, Subject, Grade, Parent, Schedule
from .forms import StudentForm, GroupForm, TeacherForm, SubjectForm, GradeForm, ParentForm, ScheduleForm
from .mixins import TeacherRequiredMixin, DeanRequiredMixin, ParentRequiredMixin, StudentRequiredMixin, StudentOrTeacherRequiredMixin
from collections import OrderedDict


def home(request):
    return render(request, 'index.html')


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


class StudentListView(DeanRequiredMixin, ListView):
    model = Student
    template_name = 'students/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class StudentCreateView(DeanRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/add.html'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно создан!")
        return super().form_valid(form)


class StudentUpdateView(DeanRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class StudentDetailView(StudentOrTeacherRequiredMixin, DetailView):
    model = Student
    template_name = 'students/detail.html'
    context_object_name = 'student'
    pk_url_kwarg = 'id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.Group:
            context['group_name'] = self.object.Group.name
        else:
            context['group_name'] = 'Не назначена'
        return context


class StudentDeleteView(DeanRequiredMixin, DeleteView):
    model = Student
    template_name = 'students/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def delete(self, request, *args, **kwargs):
        student = self.get_object()
        student_name = str(student)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Студент '{student_name}' успешно удален!")
        return response


class TeacherListView(DeanRequiredMixin, ListView):
    model = Teacher
    template_name = 'teachers/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class TeacherDetailView(DeanRequiredMixin, DetailView):
    model = Teacher
    template_name = 'teachers/detail.html'
    context_object_name = 'teacher'
    pk_url_kwarg = 'pk'


class TeacherCreateView(DeanRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class TeacherUpdateView(DeanRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class TeacherDeleteView(DeanRequiredMixin, DeleteView):
    model = Teacher
    template_name = 'teachers/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def delete(self, request, *args, **kwargs):
        teacher = self.get_object()
        teacher_name = str(teacher)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Преподаватель '{teacher_name}' успешно удален!")
        return response


class GroupListView(DeanRequiredMixin, ListView):
    model = Group
    template_name = 'groups/list.html'
    context_object_name = 'objects'


class GroupCreateView(DeanRequiredMixin, CreateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/add.html'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно создана!")
        return super().form_valid(form)


class GroupUpdateView(DeanRequiredMixin, UpdateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно обновлена!")
        return super().form_valid(form)


class GroupDetailView(TeacherRequiredMixin, DetailView):
    model = Group
    template_name = 'groups/detail.html'
    context_object_name = 'group'
    pk_url_kwarg = 'id'


class GroupDeleteView(DeanRequiredMixin, DeleteView):
    model = Group
    template_name = 'groups/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def delete(self, request, *args, **kwargs):
        group = self.get_object()
        group_name = group.name
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Группа '{group_name}' успешно удалена!")
        return response


class SubjectListView(DeanRequiredMixin, ListView):
    model = Subject
    template_name = 'subjects/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('title')


class SubjectDetailView(DeanRequiredMixin, DetailView):
    model = Subject
    template_name = 'subjects/detail.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teachers'] = self.object.teachers.all()
        return context


class SubjectCreateView(DeanRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно создан!")
        return super().form_valid(form)


class SubjectUpdateView(DeanRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно обновлен!")
        return super().form_valid(form)


class SubjectDeleteView(DeanRequiredMixin, DeleteView):
    model = Subject
    template_name = 'subjects/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def delete(self, request, *args, **kwargs):
        subject = self.get_object()
        subject_title = subject.title
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Предмет '{subject_title}' успешно удален!")
        return response


class ScheduleView(DeanRequiredMixin, ListView):
    model = Schedule
    template_name = 'schedule/main.html'
    context_object_name = 'schedules'

    def get_queryset(self):
        return Schedule.objects.select_related('group', 'subject', 'teacher', 'teacher__user').order_by('day_of_week', 'lesson_number')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['days'] = Schedule.DayOfWeek.choices
        return context


class GradesListView(DeanRequiredMixin, ListView):
    model = Grade
    template_name = 'grades/list.html'
    context_object_name = 'grades'

    def get_queryset(self):
        return Grade.objects.select_related('student', 'subject', 'student__user').order_by('-date')


class ScheduleCreateView(DeanRequiredMixin, CreateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание для группы '{form.instance.group.name}' успешно создано!")
        return super().form_valid(form)


class ScheduleUpdateView(DeanRequiredMixin, UpdateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание успешно обновлено!")
        return super().form_valid(form)


class ScheduleDeleteView(DeanRequiredMixin, DeleteView):
    model = Schedule
    template_name = 'schedule/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def delete(self, request, *args, **kwargs):
        schedule = self.get_object()
        schedule_info = str(schedule)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Расписание '{schedule_info}' успешно удалено!")
        return response


class TeacherSubjectListView(TeacherRequiredMixin, ListView):
    template_name = 'www/teacher_subject_list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        try:
            teacher = self.request.user.teacher
            return teacher.subjects.all().order_by('title')
        except Teacher.DoesNotExist:
            return Subject.objects.none()


class GroupListViewForSubject(TeacherRequiredMixin, DetailView):
    model = Subject
    template_name = 'www/group_list_for_subject.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'subject_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subject = self.get_object()
        context['groups'] = subject.groups.all().order_by('name')
        return context


class JournalView(TeacherRequiredMixin, View):
    template_name = 'www/journal.html'

    def get(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        students = Student.objects.filter(Group=group).order_by('user__last_name')

        journal_data = []
        for student in students:
            grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
            journal_data.append({
                'student': student,
                'grades': grades
            })

        form = GradeForm(group=group)

        context = {
            'subject': subject,
            'group': group,
            'journal_data': journal_data,
            'form': form
        }
        return render(request, self.template_name, context)

    def post(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        
        form = GradeForm(request.POST, group=group)
        
        if form.is_valid():
            grade = form.save(commit=False)
            grade.subject = subject
            grade.save()
            messages.success(request, f"Оценка '{grade.value}' для студента {grade.student} успешно добавлена.")
        else:
            students = Student.objects.filter(Group=group).order_by('user__last_name')
            journal_data = []
            for student in students:
                grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
                journal_data.append({
                    'student': student,
                    'grades': grades
                })
            context = {
                'subject': subject,
                'group': group,
                'journal_data': journal_data,
                'form': form
            }
            messages.error(request, "Ошибка при добавлении оценки. Проверьте данные.")
            return render(request, self.template_name, context)

        return redirect('journal', subject_id=subject_id, group_id=group_id)


class GradeUpdateView(TeacherRequiredMixin, UpdateView):
    model = Grade
    fields = ['value']
    template_name = 'www/grade_form.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def form_valid(self, form):
        messages.success(self.request, "Оценка успешно обновлена.")
        return super().form_valid(form)


class GradeDeleteView(TeacherRequiredMixin, DeleteView):
    model = Grade
    template_name = 'www/grade_confirm_delete.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def delete(self, request, *args, **kwargs):
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, "Оценка успешно удалена.")
        return response


class StudentGradesView(StudentRequiredMixin, TemplateView):
    template_name = 'www/student_grades.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            student = self.request.user.student
        except Student.DoesNotExist:
            student = None
        
        if student:
            grades = student.grades.select_related('subject').order_by('subject__title', '-date')
            
            grades_by_subject = OrderedDict()
            
            for grade in grades:
                subject_title = grade.subject.title
                if subject_title not in grades_by_subject:
                    grades_by_subject[subject_title] = []
                grades_by_subject[subject_title].append(grade)
            
            context['student'] = student
            context['grades_by_subject'] = grades_by_subject
        
        return context


class ParentListView(DeanRequiredMixin, ListView):
    model = Parent
    template_name = 'parents/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class ParentDetailView(DeanRequiredMixin, DetailView):
    model = Parent
    template_name = 'parents/detail.html'
    context_object_name = 'parent'
    pk_url_kwarg = 'pk'


class ParentCreateView(DeanRequiredMixin, CreateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class ParentUpdateView(DeanRequiredMixin, UpdateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class ParentDeleteView(DeanRequiredMixin, DeleteView):
    model = Parent
    template_name = 'parents/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def delete(self, request, *args, **kwargs):
        parent = self.get_object()
        parent_name = str(parent)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Родитель '{parent_name}' успешно удален!")
        return response


class ParentDashboardView(ParentRequiredMixin, TemplateView):
    template_name = 'www/parent_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Получаем текущего пользователя
        try:
            parent = self.request.user.parent
        except Parent.DoesNotExist:
            parent = None
        
        if parent:
            children = parent.children.all()
            
            children_data = []
            
            for child in children:
                grades = child.grades.select_related('subject').order_by('subject__title', '-date')
                
                grades_by_subject = OrderedDict()
                
                for grade in grades:
                    subject_title = grade.subject.title
                    if subject_title not in grades_by_subject:
                        grades_by_subject[subject_title] = []
                    grades_by_subject[subject_title].append(grade)
                
                children_data.append({
                    'student': child,
                    'grades_by_subject': grades_by_subject
                })
            
            context['parent'] = parent
            context['children_data'] = children_data
        
        return context


class RoleBasedRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        from users.models import CustomUser
        
        if self.request.user.role == CustomUser.Role.STUDENT:
            return reverse('student_grades')
        elif self.request.user.role == CustomUser.Role.TEACHER:
            return reverse('teacher_subjects')
        elif self.request.user.role == CustomUser.Role.PARENT:
            return reverse('parent_dashboard')
        else:
            return reverse('groups_list')



from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from users.forms import CustomUserCreationForm
from .models import Student, Group, Teacher, Subject, Grade, Parent, Schedule
from .forms import StudentForm, GroupForm, TeacherForm, SubjectForm, GradeForm, ParentForm, ScheduleForm
from .mixins import TeacherRequiredMixin, DeanRequiredMixin, ParentRequiredMixin, StudentRequiredMixin, StudentOrTeacherRequiredMixin
from collections import OrderedDict


def home(request):
    return render(request, 'index.html')


class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


class StudentListView(DeanRequiredMixin, ListView):
    model = Student
    template_name = 'students/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class StudentCreateView(DeanRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/add.html'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно создан!")
        return super().form_valid(form)


class StudentUpdateView(DeanRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def form_valid(self, form):
        messages.success(self.request, f"Студент '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class StudentDetailView(StudentOrTeacherRequiredMixin, DetailView):
    model = Student
    template_name = 'students/detail.html'
    context_object_name = 'student'
    pk_url_kwarg = 'id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object.Group:
            context['group_name'] = self.object.Group.name
        else:
            context['group_name'] = 'Не назначена'
        return context


class StudentDeleteView(DeanRequiredMixin, DeleteView):
    model = Student
    template_name = 'students/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('students_list')

    def delete(self, request, *args, **kwargs):
        student = self.get_object()
        student_name = str(student)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Студент '{student_name}' успешно удален!")
        return response


class TeacherListView(DeanRequiredMixin, ListView):
    model = Teacher
    template_name = 'teachers/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class TeacherDetailView(DeanRequiredMixin, DetailView):
    model = Teacher
    template_name = 'teachers/detail.html'
    context_object_name = 'teacher'
    pk_url_kwarg = 'pk'


class TeacherCreateView(DeanRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class TeacherUpdateView(DeanRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def form_valid(self, form):
        messages.success(self.request, f"Преподаватель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class TeacherDeleteView(DeanRequiredMixin, DeleteView):
    model = Teacher
    template_name = 'teachers/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('teachers_list')

    def delete(self, request, *args, **kwargs):
        teacher = self.get_object()
        teacher_name = str(teacher)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Преподаватель '{teacher_name}' успешно удален!")
        return response


class GroupListView(DeanRequiredMixin, ListView):
    model = Group
    template_name = 'groups/list.html'
    context_object_name = 'objects'


class GroupCreateView(DeanRequiredMixin, CreateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/add.html'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно создана!")
        return super().form_valid(form)


class GroupUpdateView(DeanRequiredMixin, UpdateView):
    model = Group
    form_class = GroupForm
    template_name = 'groups/edit.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def form_valid(self, form):
        messages.success(self.request, f"Группа '{form.instance.name}' успешно обновлена!")
        return super().form_valid(form)


class GroupDetailView(TeacherRequiredMixin, DetailView):
    model = Group
    template_name = 'groups/detail.html'
    context_object_name = 'group'
    pk_url_kwarg = 'id'


class GroupDeleteView(DeanRequiredMixin, DeleteView):
    model = Group
    template_name = 'groups/confirm_delete.html'
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('groups_list')

    def delete(self, request, *args, **kwargs):
        group = self.get_object()
        group_name = group.name
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Группа '{group_name}' успешно удалена!")
        return response


class SubjectListView(DeanRequiredMixin, ListView):
    model = Subject
    template_name = 'subjects/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('title')


class SubjectDetailView(DeanRequiredMixin, DetailView):
    model = Subject
    template_name = 'subjects/detail.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'pk'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teachers'] = self.object.teachers.all()
        return context


class SubjectCreateView(DeanRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно создан!")
        return super().form_valid(form)


class SubjectUpdateView(DeanRequiredMixin, UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'subjects/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def form_valid(self, form):
        messages.success(self.request, f"Предмет '{form.instance.title}' успешно обновлен!")
        return super().form_valid(form)


class SubjectDeleteView(DeanRequiredMixin, DeleteView):
    model = Subject
    template_name = 'subjects/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('subjects_list')

    def delete(self, request, *args, **kwargs):
        subject = self.get_object()
        subject_title = subject.title
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Предмет '{subject_title}' успешно удален!")
        return response


class ScheduleView(DeanRequiredMixin, ListView):
    model = Schedule
    template_name = 'schedule/main.html'
    context_object_name = 'schedules'

    def get_queryset(self):
        return Schedule.objects.select_related('group', 'subject', 'teacher', 'teacher__user').order_by('day_of_week', 'lesson_number')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['days'] = Schedule.DayOfWeek.choices
        return context


class GradesListView(DeanRequiredMixin, ListView):
    model = Grade
    template_name = 'grades/list.html'
    context_object_name = 'grades'

    def get_queryset(self):
        return Grade.objects.select_related('student', 'subject', 'student__user').order_by('-date')


class ScheduleCreateView(DeanRequiredMixin, CreateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание для группы '{form.instance.group.name}' успешно создано!")
        return super().form_valid(form)


class ScheduleUpdateView(DeanRequiredMixin, UpdateView):
    model = Schedule
    form_class = ScheduleForm
    template_name = 'schedule/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def form_valid(self, form):
        messages.success(self.request, f"Расписание успешно обновлено!")
        return super().form_valid(form)


class ScheduleDeleteView(DeanRequiredMixin, DeleteView):
    model = Schedule
    template_name = 'schedule/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('schedule_main')

    def delete(self, request, *args, **kwargs):
        schedule = self.get_object()
        schedule_info = str(schedule)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Расписание '{schedule_info}' успешно удалено!")
        return response


class TeacherSubjectListView(TeacherRequiredMixin, ListView):
    template_name = 'www/teacher_subject_list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        try:
            teacher = self.request.user.teacher
            return teacher.subjects.all().order_by('title')
        except Teacher.DoesNotExist:
            return Subject.objects.none()


class GroupListViewForSubject(TeacherRequiredMixin, DetailView):
    model = Subject
    template_name = 'www/group_list_for_subject.html'
    context_object_name = 'subject'
    pk_url_kwarg = 'subject_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subject = self.get_object()
        context['groups'] = subject.groups.all().order_by('name')
        return context


class JournalView(TeacherRequiredMixin, View):
    template_name = 'www/journal.html'

    def get(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        students = Student.objects.filter(Group=group).order_by('user__last_name')

        journal_data = []
        for student in students:
            grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
            journal_data.append({
                'student': student,
                'grades': grades
            })

        form = GradeForm(group=group)

        context = {
            'subject': subject,
            'group': group,
            'journal_data': journal_data,
            'form': form
        }
        return render(request, self.template_name, context)

    def post(self, request, subject_id, group_id):
        subject = get_object_or_404(Subject, pk=subject_id)
        group = get_object_or_404(Group, pk=group_id)
        
        form = GradeForm(request.POST, group=group)
        
        if form.is_valid():
            grade = form.save(commit=False)
            grade.subject = subject
            grade.save()
            messages.success(request, f"Оценка '{grade.value}' для студента {grade.student} успешно добавлена.")
        else:
            students = Student.objects.filter(Group=group).order_by('user__last_name')
            journal_data = []
            for student in students:
                grades = Grade.objects.filter(student=student, subject=subject).order_by('date')
                journal_data.append({
                    'student': student,
                    'grades': grades
                })
            context = {
                'subject': subject,
                'group': group,
                'journal_data': journal_data,
                'form': form
            }
            messages.error(request, "Ошибка при добавлении оценки. Проверьте данные.")
            return render(request, self.template_name, context)

        return redirect('journal', subject_id=subject_id, group_id=group_id)


class GradeUpdateView(TeacherRequiredMixin, UpdateView):
    model = Grade
    fields = ['value']
    template_name = 'www/grade_form.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def form_valid(self, form):
        messages.success(self.request, "Оценка успешно обновлена.")
        return super().form_valid(form)


class GradeDeleteView(TeacherRequiredMixin, DeleteView):
    model = Grade
    template_name = 'www/grade_confirm_delete.html'
    pk_url_kwarg = 'grade_id'

    def get_success_url(self):
        grade = self.get_object()
        return reverse('journal', kwargs={
            'subject_id': grade.subject.id,
            'group_id': grade.student.Group.id
        })

    def delete(self, request, *args, **kwargs):
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, "Оценка успешно удалена.")
        return response


class StudentGradesView(StudentRequiredMixin, TemplateView):
    template_name = 'www/student_grades.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        try:
            student = self.request.user.student
        except Student.DoesNotExist:
            student = None
        
        if student:
            grades = student.grades.select_related('subject').order_by('subject__title', '-date')
            
            grades_by_subject = OrderedDict()
            
            for grade in grades:
                subject_title = grade.subject.title
                if subject_title not in grades_by_subject:
                    grades_by_subject[subject_title] = []
                grades_by_subject[subject_title].append(grade)
            
            context['student'] = student
            context['grades_by_subject'] = grades_by_subject
        
        return context


class ParentListView(DeanRequiredMixin, ListView):
    model = Parent
    template_name = 'parents/list.html'
    context_object_name = 'objects'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.order_by('user__last_name')


class ParentDetailView(DeanRequiredMixin, DetailView):
    model = Parent
    template_name = 'parents/detail.html'
    context_object_name = 'parent'
    pk_url_kwarg = 'pk'


class ParentCreateView(DeanRequiredMixin, CreateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно создан!")
        return super().form_valid(form)


class ParentUpdateView(DeanRequiredMixin, UpdateView):
    model = Parent
    form_class = ParentForm
    template_name = 'parents/form.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def form_valid(self, form):
        messages.success(self.request, f"Родитель '{form.instance}' успешно обновлен!")
        return super().form_valid(form)


class ParentDeleteView(DeanRequiredMixin, DeleteView):
    model = Parent
    template_name = 'parents/confirm_delete.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('parents_list')

    def delete(self, request, *args, **kwargs):
        parent = self.get_object()
        parent_name = str(parent)
        response = super().delete(request, *args, **kwargs)
        messages.success(self.request, f"Родитель '{parent_name}' успешно удален!")
        return response


class ParentDashboardView(ParentRequiredMixin, TemplateView):
    template_name = 'www/parent_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Получаем текущего пользователя
        try:
            parent = self.request.user.parent
        except Parent.DoesNotExist:
            parent = None
        
        if parent:
            children = parent.children.all()
            
            children_data = []
            
            for child in children:
                grades = child.grades.select_related('subject').order_by('subject__title', '-date')
                
                grades_by_subject = OrderedDict()
                
                for grade in grades:
                    subject_title = grade.subject.title
                    if subject_title not in grades_by_subject:
                        grades_by_subject[subject_title] = []
                    grades_by_subject[subject_title].append(grade)
                
                children_data.append({
                    'student': child,
                    'grades_by_subject': grades_by_subject
                })
            
            context['parent'] = parent
            context['children_data'] = children_data
        
        return context


class RoleBasedRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        from users.models import CustomUser
        
        if self.request.user.role == CustomUser.Role.STUDENT:
            return reverse('student_grades')
        elif self.request.user.role == CustomUser.Role.TEACHER:
            return reverse('teacher_subjects')
        elif self.request.user.role == CustomUser.Role.PARENT:
            return reverse('parent_dashboard')
        else:
            return reverse('groups_list')



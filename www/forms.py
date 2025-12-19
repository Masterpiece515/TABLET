from django import forms
from .models import Student, Group, Teacher, Subject, Grade, Parent, Schedule


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['user', 'Group', 'image']
        labels = {
            'user': 'Пользователь',
            'Group': 'Группа',
            'image': 'Фото',
        }


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'course', 'specialty', 'description', 'subjects']
        labels = {
            'name': 'Название группы',
            'course': 'Курс',
            'specialty': 'Специальность',
            'description': 'Описание',
            'subjects': 'Предметы',
        }
        widgets = {
            'subjects': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subjects'].queryset = Subject.objects.all().order_by('title')
        self.fields['subjects'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких предметов'


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['user']
        labels = {
            'user': 'Пользователь',
        }


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['title', 'teachers']
        labels = {
            'title': 'Название предмета',
            'teachers': 'Преподаватели',
        }
        widgets = {
            'teachers': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['teachers'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
        self.fields['teachers'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких преподавателей'


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['value', 'student']

    def __init__(self, *args, **kwargs):
        group = kwargs.pop('group', None)
        super().__init__(*args, **kwargs)

        if group:
            self.fields['student'].queryset = Student.objects.filter(Group=group).order_by('user__last_name')


class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['user', 'children']
        labels = {
            'user': 'Пользователь',
            'children': 'Дети',
        }
        widgets = {
            'children': forms.CheckboxSelectMultiple,
        }


class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ['group', 'subject', 'teacher', 'day_of_week', 'lesson_number', 'classroom']
        labels = {
            'group': 'Группа',
            'subject': 'Предмет',
            'teacher': 'Преподаватель',
            'day_of_week': 'День недели',
            'lesson_number': 'Номер урока',
            'classroom': 'Кабинет',
        }
        widgets = {
            'day_of_week': forms.Select,
            'lesson_number': forms.NumberInput(attrs={'min': 1, 'max': 10}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['teacher'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
        self.fields['teacher'].required = False


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = ['name', 'course', 'specialty', 'description', 'subjects']
        labels = {
            'name': 'Название группы',
            'course': 'Курс',
            'specialty': 'Специальность',
            'description': 'Описание',
            'subjects': 'Предметы',
        }
        widgets = {
            'subjects': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subjects'].queryset = Subject.objects.all().order_by('title')
        self.fields['subjects'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких предметов'


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['user']
        labels = {
            'user': 'Пользователь',
        }


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['title', 'teachers']
        labels = {
            'title': 'Название предмета',
            'teachers': 'Преподаватели',
        }
        widgets = {
            'teachers': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['teachers'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
        self.fields['teachers'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких преподавателей'


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['value', 'student']

    def __init__(self, *args, **kwargs):
        group = kwargs.pop('group', None)
        super().__init__(*args, **kwargs)

        if group:
            self.fields['student'].queryset = Student.objects.filter(Group=group).order_by('user__last_name')


class ParentForm(forms.ModelForm):
    class Meta:
        model = Parent
        fields = ['user', 'children']
        labels = {
            'user': 'Пользователь',
            'children': 'Дети',
        }
        widgets = {
            'children': forms.CheckboxSelectMultiple,
        }


class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ['group', 'subject', 'teacher', 'day_of_week', 'lesson_number', 'classroom']
        labels = {
            'group': 'Группа',
            'subject': 'Предмет',
            'teacher': 'Преподаватель',
            'day_of_week': 'День недели',
            'lesson_number': 'Номер урока',
            'classroom': 'Кабинет',
        }
        widgets = {
            'day_of_week': forms.Select,
            'lesson_number': forms.NumberInput(attrs={'min': 1, 'max': 10}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['teacher'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
        self.fields['teacher'].required = False



    class GroupForm(forms.ModelForm):
        class Meta:
            model = Group
            fields = ['name', 'course', 'specialty', 'description', 'subjects']
            labels = {
                'name': 'Название группы',
                'course': 'Курс',
                'specialty': 'Специальность',
                'description': 'Описание',
                'subjects': 'Предметы',
            }
            widgets = {
                'subjects': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
            }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['subjects'].queryset = Subject.objects.all().order_by('title')
            self.fields['subjects'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких предметов'

    class TeacherForm(forms.ModelForm):
        class Meta:
            model = Teacher
            fields = ['user']
            labels = {
                'user': 'Пользователь',
            }

    class SubjectForm(forms.ModelForm):
        class Meta:
            model = Subject
            fields = ['title', 'teachers']
            labels = {
                'title': 'Название предмета',
                'teachers': 'Преподаватели',
            }
            widgets = {
                'teachers': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
            }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['teachers'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
            self.fields['teachers'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких преподавателей'

    class GradeForm(forms.ModelForm):
        class Meta:
            model = Grade
            fields = ['value', 'student']

        def __init__(self, *args, **kwargs):
            group = kwargs.pop('group', None)
            super().__init__(*args, **kwargs)

            if group:
                self.fields['student'].queryset = Student.objects.filter(Group=group).order_by('user__last_name')

    class ParentForm(forms.ModelForm):
        class Meta:
            model = Parent
            fields = ['user', 'children']
            labels = {
                'user': 'Пользователь',
                'children': 'Дети',
            }
            widgets = {
                'children': forms.CheckboxSelectMultiple,
            }

    class ScheduleForm(forms.ModelForm):
        class Meta:
            model = Schedule
            fields = ['group', 'subject', 'teacher', 'day_of_week', 'lesson_number', 'classroom']
            labels = {
                'group': 'Группа',
                'subject': 'Предмет',
                'teacher': 'Преподаватель',
                'day_of_week': 'День недели',
                'lesson_number': 'Номер урока',
                'classroom': 'Кабинет',
            }
            widgets = {
                'day_of_week': forms.Select,
                'lesson_number': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.fields['teacher'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
            self.fields['teacher'].required = False



        class GroupForm(forms.ModelForm):
            class Meta:
                model = Group
                fields = ['name', 'course', 'specialty', 'description', 'subjects']
                labels = {
                    'name': 'Название группы',
                    'course': 'Курс',
                    'specialty': 'Специальность',
                    'description': 'Описание',
                    'subjects': 'Предметы',
                }
                widgets = {
                    'subjects': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
                }

            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.fields['subjects'].queryset = Subject.objects.all().order_by('title')
                self.fields['subjects'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких предметов'

        class TeacherForm(forms.ModelForm):
            class Meta:
                model = Teacher
                fields = ['user']
                labels = {
                    'user': 'Пользователь',
                }

        class SubjectForm(forms.ModelForm):
            class Meta:
                model = Subject
                fields = ['title', 'teachers']
                labels = {
                    'title': 'Название предмета',
                    'teachers': 'Преподаватели',
                }
                widgets = {
                    'teachers': forms.SelectMultiple(attrs={'size': '10', 'style': 'width: 100%;'}),
                }

            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.fields['teachers'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
                self.fields[
                    'teachers'].help_text = 'Удерживайте Ctrl (или Cmd на Mac) для выбора нескольких преподавателей'

        class GradeForm(forms.ModelForm):
            class Meta:
                model = Grade
                fields = ['value', 'student']

            def __init__(self, *args, **kwargs):
                group = kwargs.pop('group', None)
                super().__init__(*args, **kwargs)

                if group:
                    self.fields['student'].queryset = Student.objects.filter(Group=group).order_by('user__last_name')

        class ParentForm(forms.ModelForm):
            class Meta:
                model = Parent
                fields = ['user', 'children']
                labels = {
                    'user': 'Пользователь',
                    'children': 'Дети',
                }
                widgets = {
                    'children': forms.CheckboxSelectMultiple,
                }

        class ScheduleForm(forms.ModelForm):
            class Meta:
                model = Schedule
                fields = ['group', 'subject', 'teacher', 'day_of_week', 'lesson_number', 'classroom']
                labels = {
                    'group': 'Группа',
                    'subject': 'Предмет',
                    'teacher': 'Преподаватель',
                    'day_of_week': 'День недели',
                    'lesson_number': 'Номер урока',
                    'classroom': 'Кабинет',
                }
                widgets = {
                    'day_of_week': forms.Select,
                    'lesson_number': forms.NumberInput(attrs={'min': 1, 'max': 10}),
                }

            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.fields['teacher'].queryset = Teacher.objects.all().order_by('user__last_name', 'user__first_name')
                self.fields['teacher'].required = False

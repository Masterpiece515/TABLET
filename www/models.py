from django.db import models

from users.models import CustomUser


class Student(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={'role': CustomUser.Role.STUDENT}
    )

    Group = models.ForeignKey('Group', on_delete=models.PROTECT, blank=True, null=True, verbose_name='Группа',
                              related_name='students')
    image = models.ImageField(upload_to='students/', verbose_name='Фото', null=True, blank=True)

    def __str__(self):
        return f'{self.user.last_name} {self.user.first_name}'

    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'


class Group(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название группы')
    course = models.IntegerField(verbose_name='Курс')
    specialty = models.CharField(max_length=200, verbose_name='Специальность')
    description = models.TextField(verbose_name='Описание', blank=True)
    subjects = models.ManyToManyField('Subject', related_name='groups')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Группа'
        verbose_name_plural = 'Группы'


class Teacher(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={'role': CustomUser.Role.TEACHER}
    )

    def __str__(self):
        return f'{self.user.last_name} {self.user.first_name}'

    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'
        ordering = ['user__last_name']


class Subject(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название предмета')
    teachers = models.ManyToManyField(Teacher, related_name='subjects', verbose_name='Преподаватели', blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Предмет'
        verbose_name_plural = 'Предметы'
        ordering = ['title']


class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name='Студент', related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name='Предмет')
    value = models.IntegerField(verbose_name='Оценка')
    date = models.DateField(auto_now_add=True, verbose_name='Дата')

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.value}"

    class Meta:
        verbose_name = 'Оценка'
        verbose_name_plural = 'Оценки'
        ordering = ['-date']


class Parent(models.Model):
    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        primary_key=True,
        limit_choices_to={'role': CustomUser.Role.PARENT}
    )
    children = models.ManyToManyField(Student, related_name='parents', verbose_name='Дети')

    def __str__(self):
        return f'{self.user.last_name} {self.user.first_name}'

    class Meta:
        verbose_name = 'Родитель'
        verbose_name_plural = 'Родители'
        ordering = ['user__last_name']


class Schedule(models.Model):
    class DayOfWeek(models.TextChoices):
        MONDAY = 'MONDAY', 'Понедельник'
        TUESDAY = 'TUESDAY', 'Вторник'
        WEDNESDAY = 'WEDNESDAY', 'Среда'
        THURSDAY = 'THURSDAY', 'Четверг'
        FRIDAY = 'FRIDAY', 'Пятница'
        SATURDAY = 'SATURDAY', 'Суббота'
        SUNDAY = 'SUNDAY', 'Воскресенье'

    group = models.ForeignKey(Group, on_delete=models.CASCADE, verbose_name='Группа', related_name='schedules')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, verbose_name='Предмет')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name='Преподаватель', blank=True, null=True)
    day_of_week = models.CharField(max_length=10, choices=DayOfWeek.choices, verbose_name='День недели')
    lesson_number = models.IntegerField(verbose_name='Номер урока')
    classroom = models.CharField(max_length=50, verbose_name='Кабинет', blank=True)

    def __str__(self):
        return f"{self.group.name} - {self.subject.title} - {self.get_day_of_week_display()}"

    class Meta:
        verbose_name = 'Расписание'
        verbose_name_plural = 'Расписания'
        ordering = ['day_of_week', 'lesson_number']
        unique_together = [['group', 'day_of_week', 'lesson_number']]

    class Meta:
        verbose_name = 'Студент'
        verbose_name_plural = 'Студенты'



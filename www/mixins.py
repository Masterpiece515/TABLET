from django.contrib.auth.mixins import AccessMixin
from users.models import CustomUser


class TeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является преподавателем,
    завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        allowed_roles = [
            CustomUser.Role.TEACHER,
            CustomUser.Role.DEAN,
        ]
        if request.user.role not in allowed_roles:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class DeanRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role != CustomUser.Role.DEAN:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class StudentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является студентом.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.STUDENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class ParentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является родителем.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.PARENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class StudentOrTeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь:
    1. Является преподавателем/завучем.
    2. ИЛИ является студентом, который просматривает СВОЮ страницу.
    3. ИЛИ является родителем одного из детей-студентов.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        allowed_roles = [CustomUser.Role.TEACHER, CustomUser.Role.DEAN]
        if request.user.role in allowed_roles or request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role == CustomUser.Role.STUDENT:
            student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
            if student_id and int(student_id) == request.user.id:
                return super().dispatch(request, *args, **kwargs)
        
        if request.user.role == CustomUser.Role.PARENT:
            try:
                parent = request.user.parent
                student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
                if student_id:
                    if parent.children.filter(user_id=int(student_id)).exists():
                        return super().dispatch(request, *args, **kwargs)
            except:
                pass
        
        return self.handle_no_permission()






class TeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является преподавателем,
    завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        allowed_roles = [
            CustomUser.Role.TEACHER,
            CustomUser.Role.DEAN,
        ]
        if request.user.role not in allowed_roles:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class DeanRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role != CustomUser.Role.DEAN:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class StudentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является студентом.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.STUDENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class ParentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является родителем.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.PARENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class StudentOrTeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь:
    1. Является преподавателем/завучем.
    2. ИЛИ является студентом, который просматривает СВОЮ страницу.
    3. ИЛИ является родителем одного из детей-студентов.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        allowed_roles = [CustomUser.Role.TEACHER, CustomUser.Role.DEAN]
        if request.user.role in allowed_roles or request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role == CustomUser.Role.STUDENT:
            student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
            if student_id and int(student_id) == request.user.id:
                return super().dispatch(request, *args, **kwargs)
        
        if request.user.role == CustomUser.Role.PARENT:
            try:
                parent = request.user.parent
                student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
                if student_id:
                    if parent.children.filter(user_id=int(student_id)).exists():
                        return super().dispatch(request, *args, **kwargs)
            except:
                pass
        
        return self.handle_no_permission()






class TeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является преподавателем,
    завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        allowed_roles = [
            CustomUser.Role.TEACHER,
            CustomUser.Role.DEAN,
        ]
        if request.user.role not in allowed_roles:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class DeanRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role != CustomUser.Role.DEAN:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class StudentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является студентом.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.STUDENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class ParentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является родителем.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.PARENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class StudentOrTeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь:
    1. Является преподавателем/завучем.
    2. ИЛИ является студентом, который просматривает СВОЮ страницу.
    3. ИЛИ является родителем одного из детей-студентов.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        allowed_roles = [CustomUser.Role.TEACHER, CustomUser.Role.DEAN]
        if request.user.role in allowed_roles or request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role == CustomUser.Role.STUDENT:
            student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
            if student_id and int(student_id) == request.user.id:
                return super().dispatch(request, *args, **kwargs)
        
        if request.user.role == CustomUser.Role.PARENT:
            try:
                parent = request.user.parent
                student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
                if student_id:
                    if parent.children.filter(user_id=int(student_id)).exists():
                        return super().dispatch(request, *args, **kwargs)
            except:
                pass
        
        return self.handle_no_permission()






class TeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является преподавателем,
    завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        allowed_roles = [
            CustomUser.Role.TEACHER,
            CustomUser.Role.DEAN,
        ]
        if request.user.role not in allowed_roles:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class DeanRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является завучем или администратором.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()

        if request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role != CustomUser.Role.DEAN:
            return self.handle_no_permission()

        return super().dispatch(request, *args, **kwargs)


class StudentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является студентом.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.STUDENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class ParentRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь является родителем.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != CustomUser.Role.PARENT:
            return self.handle_no_permission()
            
        return super().dispatch(request, *args, **kwargs)


class StudentOrTeacherRequiredMixin(AccessMixin):
    """
    Миксин, который проверяет, что пользователь:
    1. Является преподавателем/завучем.
    2. ИЛИ является студентом, который просматривает СВОЮ страницу.
    3. ИЛИ является родителем одного из детей-студентов.
    """
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        allowed_roles = [CustomUser.Role.TEACHER, CustomUser.Role.DEAN]
        if request.user.role in allowed_roles or request.user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if request.user.role == CustomUser.Role.STUDENT:
            student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
            if student_id and int(student_id) == request.user.id:
                return super().dispatch(request, *args, **kwargs)
        
        if request.user.role == CustomUser.Role.PARENT:
            try:
                parent = request.user.parent
                student_id = self.kwargs.get('id') or self.kwargs.get('pk') or self.kwargs.get('student_id')
                if student_id:
                    if parent.children.filter(user_id=int(student_id)).exists():
                        return super().dispatch(request, *args, **kwargs)
            except:
                pass
        
        return self.handle_no_permission()






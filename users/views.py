from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib import messages

def logout_view(request):
    logout(request)
    messages.info(request, "Вы успешно вышли из своего аккаунта.")
    return redirect('dashboard')















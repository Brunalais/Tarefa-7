from django.http import JsonResponse
from django.shortcuts import render

from .models import Usuario


def verificar_email(request):
    email = request.GET.get('email')
    existe = Usuario.objects.filter(email=email).exists()

    if existe:
        return JsonResponse({'status': 'erro', 'mensagem': 'E-mail já cadastrado'})
    return JsonResponse({'status': 'ok', 'mensagem': 'E-mail disponível'})


def home(request):
    return render(request, 'usuarios/verificar_email.html')

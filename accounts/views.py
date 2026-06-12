from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from forms import PerfilForm

from .forms import RegistroForm

def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("core:menu")
    else:
        form = RegistroForm()
    return render(
        request,
        "accounts/registro.html",
        {
            "form": form
        }
    )
    
@login_required
def perfil(request):

    perfil, creado = Perfil.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        form = PerfilForm(
            request.POST,
            request.FILES,
            instance=perfil
        )

        if form.is_valid():
            form.save()

    else:

        form = PerfilForm(instance=perfil)

    return render(
        request,
        "accounts/perfil.html",
        {
            "form": form
        }
    )
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from .forms import UserRegisterForm
from django.contrib.auth import logout


# Create your views here.
#creation une fonction personnalise
def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)  # On remplit le formulaire avec les données envoyées
        if form.is_valid():                    # Vérifie que tout est correct (passwords identiques, email valide…)
            form.save()                        # Sauvegarde l’utilisateur dans la base de données
            return redirect("login")           # Redirige vers la page de connexion(le  nom de l'url)
    else:
        form = UserRegisterForm()              # Si ce n’est pas un POST, on affiche un formulaire vide

    return render(request, 'register.html', {'form': form})  # Affiche le formulaire sur la page


def logout_view(req):
    logout(req)
    return redirect("login")

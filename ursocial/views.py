from django.shortcuts import render
from .forms import UserCreateForm

# Create your views here.
def create_user(request):
    message = None
    if request.method == "POST":
        form = UserCreateForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            message = f"Created user: {user.names} ({user.regno})"
            form = UserCreateForm()  # reset form after saving
    else:
        form = UserCreateForm()

    return render(request, "ursocial/create_user.html", {
        "form": form,
        "message": message,
    })
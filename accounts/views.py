

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required # Shuni qo'shing

# ... (register_view kodi shu yerda turibdi)

@login_required # Faqat tizimga kirganlar ko'ra oladi, kirmaganlarni login sahifasiga otadi
def profile_view(request):
    return render(request, 'profile.html', {'user': request.user})


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Foydalanuvchini avtomatik tizimga kirishini ta'minlaydi
            return redirect('index')  # To'g'rilangan joy: 'index_view' o'rniga 'index' qo'yildi
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


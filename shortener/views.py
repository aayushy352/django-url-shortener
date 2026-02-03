from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import ShortURL
from .utils import generate_short_code

@login_required
def dashboard(request):
    urls = ShortURL.objects.filter(user=request.user)
    return render(request, 'shortener/dashboard.html', {'urls': urls})

@login_required
def create_short_url(request):
    if request.method == 'POST':
        original_url = request.POST.get('original_url')
        short_code = generate_short_code()

        ShortURL.objects.create(
            user=request.user,
            original_url=original_url,
            short_code=short_code
        )
        return redirect('dashboard')

@login_required
def delete_url(request, id):
    url = get_object_or_404(ShortURL, id=id, user=request.user)
    url.delete()
    return redirect('dashboard')

def redirect_url(request, short_code):
    url = get_object_or_404(ShortURL, short_code=short_code)
    url.click_count += 1
    url.save()
    return redirect(url.original_url)

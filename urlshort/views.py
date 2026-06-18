from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL
from .utils import generate_short_url


def home(request):
    urls = ShortURL.objects.all()
    return render(request, 'urlshort/home.html', {'urls': urls})


def shorten_url(request):
    if request.method == 'POST':
        long_url = request.POST['long_url']
        short_code = generate_short_url()

        url = ShortURL(
            original_url=long_url,
            short_code=short_code
        )
        url.save()

        return redirect('home')

    return render(request, 'urlshort/shorten_url.html')


def redirect_to_original(request, short_code):
    url = get_object_or_404(ShortURL, short_code=short_code)
    return redirect(url.original_url)

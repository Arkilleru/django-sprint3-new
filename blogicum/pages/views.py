from django.shortcuts import render


def about(request):
    """Отобразить страницу «О проекте»."""
    template = 'pages/about.html'
    return render(request, template)


def rules(request):
    """Отобразить страницу «Наши ценности» с правилами блога."""
    template = 'pages/rules.html'
    return render(request, template)

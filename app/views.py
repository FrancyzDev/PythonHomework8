from datetime import datetime
from django.http import HttpRequest
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        
        if form.is_valid():
            form_cleaned_data = form.cleaned_data
            firstname = form_cleaned_data.get('firstname')
            surname = form_cleaned_data.get('surname')
            current_hour = datetime.now().hour
            greeting_text = get_greeting_text(current_hour, firstname, surname)
            messages.success(request, 'Ваша заявка успішно надіслана! Дякуємо.')
            return render(request, 'app/greeting.html', {
                'title': 'Вітання!',
                'greeting': greeting_text,
                'hour': current_hour,
            })

        else:
            # якщо є помилки валідації
            messages.error(request, 'Будь ласка, виправте помилки у формі.')
            
    else:
        # GET-запит - порожня форма
        form = ContactForm()

    return render(request, 'app/contact.html', {
        'form': form,
        'title': 'Надішліть вашi данi',
        'year': datetime.now().year
    })


def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/index.html',
        {
            'title': 'Home Page',
            'year': datetime.now().year,
        }
    )

def get_greeting_text(hour, firstname, surname):
    if 6 <= hour < 12:
        time_of_day = "Доброго ранку"
    elif 12 <= hour < 18:
        time_of_day = "Доброго дня"
    elif 18 <= hour < 23:
        time_of_day = "Доброго вечора"
    else:
        time_of_day = "Доброї ночі"
    
    return f"{time_of_day}, {firstname} {surname}"

def greeting(request):
    return render(
        request,
        'app/greeting.html',
        {
            'title': 'Вітання!',
            'greeting': 'Будь ласка, заповніть форму!',
            'year': datetime.now().year,
        }
    )


def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title': 'About',
            'message': 'Your application description page.',
            'year': datetime.now().year,
        }
    )
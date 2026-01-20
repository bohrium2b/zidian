from django.shortcuts import render
from api.models import Word

# Create your views here.
def index(request):
    words = Word.objects.all()
    return render(request, 'dictionary/index.html', {'words': words})


def new_word(request):
    return render(request, 'dictionary/new_word.html')


def edit_word(request, word_id):
    word = Word.objects.get(id=word_id)
    return render(request, 'dictionary/edit_word.html', {'word': word})


def view_word(request, word_id):
    word = Word.objects.get(id=word_id)
    return render(request, 'dictionary/view_word.html', {'word': word})
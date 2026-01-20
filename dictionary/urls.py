from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('word/create', views.new_word, name='new_word'),
    path('word/edit/<int:word_id>/', views.edit_word, name='edit_word'),
    path('word/<int:word_id>/', views.view_word, name='view_word'),
]
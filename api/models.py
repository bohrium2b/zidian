from django.db import models

# Create your models here.
class Word(models.Model):
    text = models.CharField(max_length=100, unique=True)
    pinyin = models.CharField(max_length=100)
    definition = models.TextField()
    part_of_speech = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.text


class ExampleSentence(models.Model):
    word = models.ForeignKey(Word, related_name='example_sentences', on_delete=models.CASCADE)
    sentence = models.TextField()
    translation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.sentence

class UserProfile(models.Model):
    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    favorite_words = models.ManyToManyField(Word, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username

class WordList(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    words = models.ManyToManyField(Word, related_name='word_lists')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
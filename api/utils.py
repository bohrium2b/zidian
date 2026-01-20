from pathlib import Path
from json import load
from django.conf import settings

from ollama import Client
from pydantic import BaseModel

class ExampleSentence(BaseModel):
    sentence: str
    translation: str

def load_dictionary_file():
    dictionary_path = Path(settings.BASE_DIR) / 'data' / 'dictionary.json'
    with open(dictionary_path, 'r', encoding='utf-8') as file:
        dictionary_data = load(file)
    return dictionary_data


def dictionary_lookup(word_text):
    dictionary_data = load_dictionary_file()
    return dictionary_data.get(word_text, None)

def get_ollama_client():
    return Client(host=settings.OLLAMA_HOST)

def generate_example_sentence(word_text, definition, difficulty_level):
    client = get_ollama_client()
    prompt = str({"word": word_text, "definition": definition})
    model = settings.OLLAMA_MODEL[difficulty_level]
    response = client.generate(model=model, prompt=prompt, format=ExampleSentence.model_json_schema())
    print(response.response)
    return response


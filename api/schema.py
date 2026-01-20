import json
import graphene
from graphene_django import DjangoObjectType
from .models import Word, ExampleSentence, UserProfile, WordList
from .utils import dictionary_lookup, generate_example_sentence

class WordType(DjangoObjectType):
    class Meta:
        model = Word
        fields = "__all__"


class WordMutation(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=False)
        text = graphene.String(required=True)
        pinyin = graphene.String(required=True)
        definition = graphene.String(required=True)
        part_of_speech = graphene.String(required=True)

    word = graphene.Field(WordType)

    @classmethod
    def mutate(cls, root, info, text, pinyin, definition, part_of_speech, id=None):
        # Check if the word already exists
        try:
            word = Word.objects.get(id=id)
            word.text = text
            word.pinyin = pinyin
            word.definition = definition
            word.part_of_speech = part_of_speech
            word.save()
            return WordMutation(word=word)
        except Word.DoesNotExist:
            pass
        word = Word(
            text=text,
            pinyin=pinyin,
            definition=definition,
            part_of_speech=part_of_speech
        )
        word.save()
        return WordMutation(word=word)
    



class ExampleSentenceType(DjangoObjectType):
    class Meta:
        model = ExampleSentence
        fields = "__all__"


class ExampleSentenceMutation(graphene.Mutation):
    class Arguments:
        word_id = graphene.ID(required=True)
        sentence = graphene.String(required=True)
        translation = graphene.String(required=True)

    example_sentence = graphene.Field(ExampleSentenceType)

    @classmethod
    def mutate(cls, root, info, word_id, sentence, translation):
        word = Word.objects.get(id=word_id)
        example_sentence = ExampleSentence(
            word=word,
            sentence=sentence,
            translation=translation
        )
        example_sentence.save()
        return ExampleSentenceMutation(example_sentence=example_sentence)


class UserProfileType(DjangoObjectType):
    class Meta:
        model = UserProfile
        fields = "__all__"


class UserProfileMutation(graphene.Mutation):
    class Arguments:
        username = graphene.String(required=True)
        email = graphene.String(required=True)

    user_profile = graphene.Field(UserProfileType)

    @classmethod
    def mutate(cls, root, info, username, email):
        user_profile = UserProfile(
            username=username,
            email=email
        )
        user_profile.save()
        return UserProfileMutation(user_profile=user_profile)


class WordListType(DjangoObjectType):
    class Meta:
        model = WordList
        fields = "__all__"


class WordListMutation(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        description = graphene.String()

    word_list = graphene.Field(WordListType)

    @classmethod
    def mutate(cls, root, info, name, description=""):
        word_list = WordList(
            name=name,
            description=description
        )
        word_list.save()
        return WordListMutation(word_list=word_list)


class DictionaryLookupType(graphene.ObjectType):
    """
    Custom type for dictionary lookups that aren't already in database (e.g., external API results).
    """
    text = graphene.String()
    entry = graphene.String()


class GenerateExampleSentenceType(graphene.ObjectType):
    """
    Custom type for generated example sentences from external sources.
    """
    sentence = graphene.String()
    translation = graphene.String()


class Mutation(graphene.ObjectType):
    create_word = WordMutation.Field()
    update_word = WordMutation.Field()
    create_example_sentence = ExampleSentenceMutation.Field()
    update_example_sentence = ExampleSentenceMutation.Field()
    create_user_profile = UserProfileMutation.Field()
    create_word_list = WordListMutation.Field()


class Query(graphene.ObjectType):
    all_words = graphene.List(WordType)
    word_by_text = graphene.Field(WordType, text=graphene.String(required=True))
    dictionary_lookup = graphene.Field(DictionaryLookupType, text=graphene.String(required=True))
    example_sentence_generate = graphene.Field(ExampleSentenceType, word_id=graphene.ID(required=True), difficulty=graphene.String(default_value="medium"))
    

    def resolve_all_words(root, info):
        return Word.objects.all()

    def resolve_word_by_text(root, info, text):
        try:
            return Word.objects.get(text=text)
        except Word.DoesNotExist:
            return None
    
    def resolve_dictionary_lookup(root, info, text):
        # Placeholder for external dictionary lookup logic
        # In a real implementation, this would call an external API
        entry = dictionary_lookup(text)
        if entry:
            return DictionaryLookupType(text=text, entry=entry)
        raise Exception("Word not found in external dictionary.")
    
    def resolve_example_sentence_generate(root, info, word_id, difficulty="medium"):
        # Placeholder for external example sentence lookup logic
        # In a real implementation, this would call an external API
        try:
            word = Word.objects.get(id=word_id)
            result = generate_example_sentence(word.text, word.definition, difficulty_level=difficulty)
            sentence_data = json.loads(result.response)
            sentence = sentence_data["sentence"]
            translation = sentence_data["translation"]
            return ExampleSentence(
                word=word,
                sentence=sentence,
                translation=translation
            )
        except Word.DoesNotExist:
            raise Exception("Word not found.")

schema = graphene.Schema(query=Query, mutation=Mutation)

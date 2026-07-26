from localization.fa import TEXTS as FA_TEXTS
from localization.en import TEXTS as EN_TEXTS


class Translator:

    def __init__(self):

        self.languages = {
            "fa": FA_TEXTS,
            "en": EN_TEXTS,
        }


    def get(
            self,
            language: str,
            key: str,
            **kwargs,
    ):
        texts = self.languages.get(language)

        if texts is None:
            texts = FA_TEXTS

        text = texts.get(key, key)

        return text.format(**kwargs)

translator = Translator()
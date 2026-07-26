from telegram.ext import Application
from .start import start_handler, language_handler
from .register import register_handler, cancel_register_handler


def register_handlers(application: Application):

    application.add_handler(start_handler)
    application.add_handler(language_handler)

    application.add_handler(register_handler)
    application.add_handler(cancel_register_handler)
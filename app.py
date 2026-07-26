from telegram.ext import Application
from handlers import register_handlers
from config import BOT_TOKEN

def create_application() -> Application:
    application = Application.builder().token(BOT_TOKEN).build()

    register_handlers(application)

    return application


def main():
    app = create_application()

    print("Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()
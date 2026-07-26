from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CommandHandler, CallbackQueryHandler
from services.vendor_service import VendorService
from localization.translator import translator


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user     = update.effective_user

    service  = VendorService()

    language = service.get_language(
        update.effective_user.id
    )

    if language is None:

        keyboard = [
            [
                InlineKeyboardButton(
                    translator.get("fa", "buttons.persian"),
                    callback_data="lang_fa"
                ),
                InlineKeyboardButton(
                    translator.get("fa", "buttons.english"),
                    callback_data="lang_en"
                ),
            ]
        ]

        await update.message.reply_text(
            translator.get(
                "en",
                "start.choose_language",
            ),
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

        return


    await update.message.reply_text(
        translator.get(
            language,
            "welcome",
            name=user.first_name,
        )
    )


async def change_language(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    language = query.data.replace("lang_", "")

    service = VendorService()

    saved = service.set_language(
        telegram_user_id=query.from_user.id,
        language=language,
    )

    if not saved:
        await query.edit_message_text(
            translator.get(
                language,
                "error.language_save",
            )
        )

        return

    await query.edit_message_text(
        translator.get(
            language,
            "language.changed",
        )
    )

    await context.bot.send_message(
        chat_id=query.message.chat.id,
        text=translator.get(
            language,
            "welcome",
            name=query.from_user.first_name,
        )
    )

start_handler = CommandHandler(
    "start",
    start
)


language_handler = CallbackQueryHandler(
    change_language,
    pattern=r"^lang_",
)
from telegram import Update
from telegram.ext import ConversationHandler, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
import re
from services.vendor_service import VendorService
from localization.translator import translator


BUSINESS_NAME, CHANNEL_USERNAME = range(2)

def get_user_language(user_id):
    service  = VendorService()

    language = service.get_language(user_id)

    return language or "en"


def normalize_channel_username(text):
    text = text.strip()

    text = text.replace("https://t.me/", "")

    text = text.replace("http://t.me/", "")

    if text.startswith("@"):
        text = text[1:]

    if not re.fullmatch(r"[a-zA-Z0-9_]{5,32}", text):
        return None

    return f"@{text}"


async def register(update: Update, context: ContextTypes.DEFAULT_TYPE):
    service  = VendorService()

    status   = service.get_registration_status(
        update.effective_user.id
    )

    language = get_user_language(update.effective_user.id)

    if status:

        keyboard = [
            [
                InlineKeyboardButton(
                    translator.get(
                        language,
                        "buttons.cancel"
                    ),
                    callback_data="cancel_register"
                )
            ]
        ]

        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(
            translator.get(
                language,
                f"register.{status['status']}"
            ),
            reply_markup=reply_markup
        )

        return ConversationHandler.END


    await update.message.reply_text(
        translator.get(
            language,
            "register.business_name",
        )
    )

    return BUSINESS_NAME


async def get_business_name(update, context):

    business_name                      = update.message.text

    context.user_data["business_name"] = business_name

    await update.message.reply_text(
        translator.get(
            get_user_language(update.effective_user.id),
            "register.channel_username",
        )
    )

    return CHANNEL_USERNAME


async def get_channel(update, context):
    channel                      = update.message.text

    channel                      = normalize_channel_username(channel)

    if not channel:
        await update.message.reply_text(
            translator.get(
                get_user_language(update.effective_user.id),
                "register.invalid_channel",
            )
        )

        return CHANNEL_USERNAME

    context.user_data["channel"] = channel

    service = VendorService()

    result  = service.register(
        telegram_user_id=update.effective_user.id,
        telegram_username=update.effective_user.username,
        business_name=context.user_data["business_name"],
        channel_username=context.user_data["channel"],
    )

    language = get_user_language(update.effective_user.id)

    await update.message.reply_text(
        translator.get(
            language,
            f"register.{result['status']}"
        )
    )

    return ConversationHandler.END


async def cancel_register(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    await query.edit_message_text(
        translator.get(
            get_user_language(update.effective_user.id),
            "register.cancelled",
        )
    )

    context.user_data.clear()

    return ConversationHandler.END


register_handler = ConversationHandler(
    entry_points =[
        CommandHandler("register", register)
    ],

    states       ={

        BUSINESS_NAME: [
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                get_business_name
            )
        ],

        CHANNEL_USERNAME: [
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                get_channel
            )
        ],

    },

    fallbacks=[]
)

cancel_register_handler = CallbackQueryHandler(
    cancel_register,
    pattern="^cancel_register$"
)
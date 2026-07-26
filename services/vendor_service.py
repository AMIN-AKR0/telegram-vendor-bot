from database.vendor_repository import VendorRepository
from models.vendor import Vendor


class VendorService:
    def __init__(self):
        self.repository = VendorRepository()


    def register(self, telegram_user_id: int, telegram_username: str, business_name: str, channel_username: str):
        vendor = self.repository.get_vendor_by_telegram_id(
            telegram_user_id
        )

        if vendor:
            if (
                    not vendor["business_name"]
                    and not vendor["channel_username"]
            ):
                completed = self.repository.complete_registration(
                    telegram_user_id=telegram_user_id,
                    telegram_username=telegram_username,
                    business_name=business_name,
                    channel_username=channel_username,
                )

                if not completed:
                    return {
                        "success": False,
                        "status": "database_error"
                    }

                return {
                    "success": True,
                    "status": "success",
                }

            return {
                "success": False,
                "status": vendor["status"]
            }


        vendor = Vendor(
            telegram_user_id=telegram_user_id,
            telegram_chat_id=telegram_user_id,
            telegram_username=telegram_username,
            business_name=business_name,
            channel_username=channel_username,
        )

        created = self.repository.create_vendor(vendor)

        if not created:
            return {
                "success": False,
                "status": "database_error"
            }

        return {
            "success": True,
            "status": "success"
        }


    def get_registration_status(self, telegram_user_id: int):
        vendor = self.repository.get_vendor_by_telegram_id(
            telegram_user_id
        )

        if not vendor:
            return None

        if (
                not vendor["business_name"]
                and not vendor["channel_username"]
        ):
            return None

        status = vendor["status"]

        if status == "pending":
            return {
                "registered": True,
                "status": "pending"
            }

        if status == "approved":
            return {
                "registered": True,
                "status": "approved"
            }

        if status == "blocked":
            return {
                "registered": True,
                "status": "blocked"
            }

        return None


    def get_language(self, telegram_user_id: int):

        return self.repository.get_language(telegram_user_id)


    def set_language(self, telegram_user_id: int, language: str):

        return self.repository.set_language(telegram_user_id,language)
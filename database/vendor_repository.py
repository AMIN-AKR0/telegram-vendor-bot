from datetime import datetime
from database.connection import DatabaseConnection
from models.vendor import Vendor


class VendorRepository:

    def __init__(self):
        self.db         = DatabaseConnection()
        self.connection = self.db.connect()


    def create_vendor(self, vendor: Vendor):
        cursor     = None

        try:
            cursor = self.connection.cursor()

            query  = """
                    INSERT INTO wp_telegram_vendors
                    (
                    telegram_user_id,
                    telegram_chat_id,
                    telegram_username,
                    business_name,
                    channel_username,
                    status,
                    posts_count,
                    created_at,
                    updated_at
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s
                    )
                    """

            now   = datetime.now()

            cursor.execute(
                query,
                (
                    vendor.telegram_user_id,
                    vendor.telegram_chat_id,
                    vendor.telegram_username,
                    vendor.business_name,
                    vendor.channel_username,
                    vendor.status,
                    vendor.posts_count,
                    now,
                    now,
                )
            )

            self.connection.commit()

            return True


        except Exception as e:
            print(f"Database Error: {e}")

            return False


        finally:
            if cursor:
                cursor.close()


    def vendor_exists(self, telegram_user_id: int) -> bool:
        cursor = self.connection.cursor(dictionary=True)

        query  = """
        SELECT id
        FROM wp_telegram_vendors
        WHERE telegram_user_id = %s
        LIMIT 1
        """

        cursor.execute(query, (telegram_user_id,))

        vendor  = cursor.fetchone()

        cursor.close()

        return vendor is not None


    def get_vendor_by_telegram_id(self, telegram_user_id: int):
        cursor = None

        try:
            cursor = self.connection.cursor(dictionary=True)

            query  = """
                    SELECT *
                    FROM wp_telegram_vendors
                    WHERE telegram_user_id = %s LIMIT 1 \
                    """

            cursor.execute(query, (telegram_user_id,))

            vendor = cursor.fetchone()

            return vendor


        except Exception as e:
            print(f"Database Error: {e}")

            return None


        finally:
            if cursor:
                cursor.close()


    def get_language(self, telegram_user_id: int):
        cursor = None

        try:
            cursor = self.connection.cursor(dictionary=True)

            query  = """
                    SELECT language
                    FROM wp_telegram_vendors
                    WHERE telegram_user_id = %s
                        LIMIT 1 \
                    """

            cursor.execute(query, (telegram_user_id,))

            vendor  = cursor.fetchone()

            if not vendor:
                return None

            return vendor["language"]


        except Exception as e:
            print(f"Database Error: {e}")

            return None


        finally:
            if cursor:
                cursor.close()


    def set_language(self, telegram_user_id: int, language: str):
        cursor = None

        try:
            cursor = self.connection.cursor(dictionary=True)

            query = """
                    SELECT id
                    FROM wp_telegram_vendors
                    WHERE telegram_user_id = %s LIMIT 1 \
                    """

            cursor.execute(query, (telegram_user_id,))

            vendor = cursor.fetchone()

            if vendor:

                query = """
                        UPDATE wp_telegram_vendors
                        SET language = %s
                        WHERE telegram_user_id = %s \
                        """

                cursor.execute(
                    query,
                    (
                        language,
                        telegram_user_id,
                    )
                )

            else:

                now = datetime.now()

                query = """
                        INSERT INTO wp_telegram_vendors
                        (telegram_user_id, \
                         telegram_chat_id, \
                         telegram_username, \
                         business_name, \
                         channel_username, \
                         language, \
                         status, \
                         posts_count, \
                         created_at, \
                         updated_at)
                        VALUES (%s,
                                %s,
                                %s,
                                %s,
                                %s,
                                %s,
                                %s,
                                %s,
                                %s,
                                %s) \
                        """

                cursor.execute(
                    query,
                    (
                        telegram_user_id,
                        telegram_user_id,
                        None,
                        "",
                        "",
                        language,
                        "pending",
                        0,
                        now,
                        now,
                    )
                )

            self.connection.commit()

            return True

        except Exception as e:

            print(f"Database Error: {e}")

            return False

        finally:

            if cursor:
                cursor.close()


    def complete_registration(self, telegram_user_id: int, telegram_username: str, business_name: str, channel_username: str):
        cursor = None

        try:
            cursor = self.connection.cursor()

            now = datetime.now()

            query = """
                    UPDATE wp_telegram_vendors
                    SET telegram_username = %s,
                        business_name     = %s,
                        channel_username  = %s,
                        telegram_chat_id  = %s,
                        updated_at        = %s
                    WHERE telegram_user_id = %s \
                    """

            cursor.execute(
                query,
                (
                    telegram_username,
                    business_name,
                    channel_username,
                    telegram_user_id,
                    now,
                    telegram_user_id,
                )
            )

            self.connection.commit()

            return True

        except Exception as e:

            print(f"Database Error: {e}")

            return False

        finally:

            if cursor:
                cursor.close()
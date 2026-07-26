from dataclasses import dataclass
from datetime import datetime


@dataclass
class Vendor:
    telegram_user_id: int
    telegram_chat_id: int
    telegram_username: str | None
    business_name: str
    channel_username: str

    channel_id: int | None = None

    status: str = "pending"

    posts_count: int = 0

    last_activity: datetime | None = None

    approved_at: datetime | None = None
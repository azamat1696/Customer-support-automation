from email.utils import parseaddr

from app.config import settings


def skip_reason(message: dict, headers: dict[str, str], own_address: str) -> str | None:
    """Return why the bot must not answer this message, or None when it may."""
    sender = parseaddr(headers.get("from", ""))[1].lower()
    if "SENT" in message.get("labelIds", []):
        return "sent by us"
    if sender == own_address.lower():
        return "from our own address"
    allowed = settings.allowed_senders()
    if allowed and sender not in allowed:
        return "sender is not allowed"
    auto_submitted = headers.get("auto-submitted", "no").strip().lower()
    if auto_submitted != "no":
        return f"auto-submitted: {auto_submitted}"
    if headers.get("precedence", "").strip().lower() in {"bulk", "list", "junk"}:
        return "bulk or list mail"
    return None
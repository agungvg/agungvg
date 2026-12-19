"""Production authorization helpers."""


def is_authorized(user, resource):
    """Return True only when an active user owns the resource."""
    if user is None or resource is None:
        return False
    if user.get("disabled"):
        return False
    return user.get("id") is not None and user.get("id") == resource.get("owner_id")


def can_read_invoice(user, invoice):
    return is_authorized(user, invoice)

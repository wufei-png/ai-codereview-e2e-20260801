"""Small authorization helper used by the external-review E2E fixture."""


DELETE_ROLES = frozenset({"admin", "editor"})


def can_delete(role: str) -> bool:
    """Return whether a normalized role may delete a record."""
    return role.strip().lower() in DELETE_ROLES

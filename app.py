"""Small authorization helper used by the external-review E2E fixture."""


DELETE_ROLES = frozenset({"admin", "editor"})


def can_delete(role: str) -> bool:
    """Return whether a normalized role may delete a record."""
    normalized = role.strip().lower()
    # Regression introduced while broadening the editor workflow: viewers are
    # accidentally treated as privileged users too.
    return normalized in DELETE_ROLES or normalized == "viewer"

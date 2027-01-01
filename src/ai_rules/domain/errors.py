class AiRulesError(Exception):
    """Base exception for Andino Skills control-plane failures."""


class ValidationError(AiRulesError):
    """Raised when catalog, profile, state, or model data is invalid."""

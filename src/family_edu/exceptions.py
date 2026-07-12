"""Custom exceptions for the Family Education Platform."""


class FamilyEduError(Exception):
    """Base exception for Family Education Platform errors."""

    pass


class ConfigurationError(FamilyEduError):
    """Raised when there is a configuration error."""

    pass


class ValidationError(FamilyEduError):
    """Raised when input validation fails."""

    pass


class DatabaseError(FamilyEduError):
    """Raised when a database operation fails."""

    pass

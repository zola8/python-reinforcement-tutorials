class OutOfBoundsError(ValueError):
    """Raised when a position lies outside the grid."""


class CellOccupiedError(ValueError):
    """Raised when a position is not usable (already occupied)."""

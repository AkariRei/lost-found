from enum import StrEnum


class UserRole(StrEnum):
    STUDENT = "student"
    ADMIN = "admin"


class ReportReason(StrEnum):
    SPAM = "spam"
    INAPPROPRIATE = "inappropriate"
    PERSONAL_DATA = "personal_data"
    OTHER = "other"


class ReportStatus(StrEnum):
    PENDING = "pending"
    DISMISSED = "dismissed"
    HIDDEN = "hidden"


class ReportDecision(StrEnum):
    DISMISS = "dismiss"
    HIDE = "hide"


class ItemKind(StrEnum):
    LOST = "lost"
    FOUND = "found"


class ItemStatus(StrEnum):
    OPEN = "open"
    RETURNED = "returned"


class ClaimStatus(StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class ClaimDecision(StrEnum):
    ACCEPT = "accept"
    REJECT = "reject"


class Category(StrEnum):
    ELECTRONICS = "electronics"
    KEYS = "keys"
    DOCUMENTS = "documents"
    ACCESSORIES = "accessories"
    CLOTHING = "clothing"
    OTHER = "other"


class Location(StrEnum):
    LIBRARY = "library"
    MAIN = "main"
    CAFETERIA = "cafeteria"
    SPORTS = "sports"
    DORM = "dorm"
    OTHER = "other"

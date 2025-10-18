from enum import Enum

from pydantic import BaseModel, HttpUrl


class ResourceLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class ResourceCategory(str, Enum):
    AUTHENTICATION = "authentication"
    AUTHORIZATION = "authorization"
    CRYPTOGRAPHY = "cryptography"
    API_SECURITY = "api_security"
    WEB_VULNERABILITIES = "web_vulnerabilities"
    SECURE_CODING = "secure_coding"
    OWASP = "owasp"
    TESTING = "testing"


class StudyResource(BaseModel):
    id: int
    title: str
    level: ResourceLevel
    category: ResourceCategory
    summary: str
    url: HttpUrl
    order: int


class StudyPath(BaseModel):
    resources: list[StudyResource]
    total_resources: int

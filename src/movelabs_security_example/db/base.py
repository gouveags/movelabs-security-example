from abc import ABC, abstractmethod

from movelabs_security_example.models.study_resource import StudyResource
from movelabs_security_example.models.user import UserInDB


class Database(ABC):
    @abstractmethod
    def get_user(self, username: str) -> UserInDB | None:
        pass

    @abstractmethod
    def create_user(self, user: UserInDB) -> UserInDB:
        pass

    @abstractmethod
    def get_all_study_resources(self) -> list[StudyResource]:
        pass

    @abstractmethod
    def get_study_resource(self, resource_id: int) -> StudyResource | None:
        pass

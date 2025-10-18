import json
from pathlib import Path

from movelabs_security_example.db.base import Database
from movelabs_security_example.models.study_resource import StudyResource
from movelabs_security_example.models.user import UserInDB


class JSONDatabase(Database):
    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.users_file = data_dir / "users.json"
        self.resources_file = data_dir / "study_resources.json"
        self._ensure_files_exist()

    def _ensure_files_exist(self):
        self.data_dir.mkdir(parents=True, exist_ok=True)
        if not self.users_file.exists():
            self._write_json(self.users_file, {})
        if not self.resources_file.exists():
            self._write_json(self.resources_file, [])

    def _read_json(self, file_path: Path) -> dict | list:
        with open(file_path) as f:
            return json.load(f)

    def _write_json(self, file_path: Path, data: dict | list):
        with open(file_path, "w") as f:
            json.dump(data, f, indent=2, default=str)

    def get_user(self, username: str) -> UserInDB | None:
        users = self._read_json(self.users_file)
        user_data = users.get(username)
        return UserInDB(**user_data) if user_data else None

    def create_user(self, user: UserInDB) -> UserInDB:
        users = self._read_json(self.users_file)
        users[user.username] = user.model_dump()
        self._write_json(self.users_file, users)
        return user

    def get_all_study_resources(self) -> list[StudyResource]:
        resources_data = self._read_json(self.resources_file)
        return [StudyResource(**r) for r in resources_data]

    def get_study_resource(self, resource_id: int) -> StudyResource | None:
        resources = self.get_all_study_resources()
        return next((r for r in resources if r.id == resource_id), None)

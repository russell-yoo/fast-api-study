from datetime import datetime

from ulid import ULID

from user.domain.exceptions import UserAlreadyExistsException, UserNotFoundException
from user.domain.repository.user_repo import IUserRepository
from user.domain.user import User
from utils.crypto import Crypto


class UserService:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo
        self.ulid = ULID()
        self.crypto = Crypto()

    def create_user(self, name: str,
                    email: str,
                    password: str,
                    memo: str | None = None
                    ) -> User:
        try:
            self.user_repo.find_by_email(email)
            # If user is found, raise exception
            raise UserAlreadyExistsException(email)
        except UserNotFoundException:
            # User not found, we can proceed with creation
            pass

        now = datetime.now()
        user: User = User(
            id=self.ulid.generate(),
            name=name,
            email=email,
            memo=memo,
            password=self.crypto.encrypt(password),
            created_at=now,
            updated_at=now
        )
        self.user_repo.save(user)
        return user

    def update_user(self,
                    user_id: str,
                    name: str | None = None,
                    password: str | None = None,
                    ):
        user = self.user_repo.find_by_id(user_id)

        if name:
            user.name = name

        if password:
            user.password = self.crypto.encrypt(password)

        user.updated_at = datetime.now()

        self.user_repo.update(user)

        return user

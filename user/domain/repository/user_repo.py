from abc import ABCMeta

from user.domain.user import User


class IUserRepository(metaclass=ABCMeta):
    @classmethod
    def save(cls, user: User) -> User:
        raise NotImplementedError

    @classmethod
    def find_by_email(cls, email: str) -> User:
        raise NotImplementedError

    @classmethod
    def find_by_id(cls, user_id: str) -> User:
        raise NotImplementedError

    @classmethod
    def update(cls, user: User) -> User:
        raise NotImplementedError

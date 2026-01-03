from databases import SessionLocal
from user.domain.exceptions import UserNotFoundException
from user.domain.repository.user_repo import IUserRepository
from user.domain.user import User as UserVO
from user.infra.db_models.user import User
from utils.db_utils import row_to_dict


class UserRepository(IUserRepository):
    @classmethod
    def save(cls, user: UserVO) -> UserVO:
        new_user = User(
            id=user.id,
            name=user.name,
            email=user.email,
            memo=user.memo,
            password=user.password,
            created_at=user.created_at,
            updated_at=user.updated_at
        )

        with SessionLocal() as db:
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
        return UserVO(**row_to_dict(new_user))

    @classmethod
    def find_by_email(cls, email: str) -> UserVO:
        with SessionLocal() as db:
            user = db.query(User).filter(User.email == email).first()

        if not user:
            raise UserNotFoundException(email)

        return UserVO(**row_to_dict(user))

    @classmethod
    def find_by_id(cls, user_id: str) -> UserVO:
        with SessionLocal() as db:
            user = db.query(User).filter(User.id == user_id).first()

        if not user:
            raise UserNotFoundException(user_id)

        return UserVO(**row_to_dict(user))

    @classmethod
    def update(cls, user: User) -> User:
        with SessionLocal() as db:
            user = db.query(User).filter(User.id == user.id).first()

            if not user:
                raise UserNotFoundException(user.id)

            user.name = user.name
            user.password = user.password
            user.updated_at = user.updated_at
            db.add(user)
            db.commit()
            db.refresh(user)
        return UserVO(**row_to_dict(user))

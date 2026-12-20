from user_backend.db.session import engine
from user_backend.models.user import User


def initdb():
    User.metadata.create_all(engine)
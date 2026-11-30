from flask_login import UserMixin
from sqlalchemy.orm import mapped_column, Mapped, DeclarativeBase
from sqlalchemy import String
from flask_sqlalchemy import SQLAlchemy

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# class User(db.Model, UserMixin):
#     __tablename__ = "user"
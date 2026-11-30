# from flask_login import UserMixin
# from sqlalchemy.orm import mapped_column, Mapped, DeclarativeBase
# from sqlalchemy import String, Integer, Boolean, Float
# from flask_sqlalchemy import SQLAlchemy
# from typing import List

# class Base(DeclarativeBase):
#     pass

# db = SQLAlchemy(model_class=Base)

# class Cafe(db.Model):
#     __tablename__ = "cafe"
#     id: Mapped[int] = mapped_column(Integer, primary_key=True, nullable=False, unique=True)
#     name: Mapped[str] = mapped_column(String(250), nullable=False, unique=True)
#     map_url: Mapped[str] = mapped_column(String(500), nullable=True)
#     img_url: Mapped[str] = mapped_column(String(500), nullable=True)
#     location: Mapped[str] = mapped_column(String(250), nullable=True)
#     has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=True)
#     has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=True)
#     has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=True)
#     can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=True)
#     seats: Mapped[str] = mapped_column(String(250), nullable=True)
#     coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)

# # class User(db.Model, UserMixin):
# #     __tablename__ = "user"
from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    # Quy tắc đặt tên khóa và ràng buộc, để migration sau này sửa được theo tên -> naming_convention
    metadata = MetaData(
        naming_convention={
            "ix": "ix_%(table_name)s_%(column_0_N_name)s",  # index, example "ix_user_email"
            "uq": "uq_%(table_name)s_%(column_0_N_name)s",  # unique constraint, example "uq_user_email"
            "ck": "ck_%(table_name)s_%(constraint_name)s",  # check constraint, example "ck_user_age_positive"
            "fk": "fk_%(table_name)s_%(column_0_name)s",  # foreign key, example "fk_user_address_id"
            "pk": "pk_%(table_name)s",  # primary key, example "pk_user"
        }
    )

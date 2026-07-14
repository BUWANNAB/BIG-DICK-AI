from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from database.db import Base



class Session(Base):

    __tablename__ = "sessions"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    session_id = Column(
        String(100),
        unique=True,
        index=True
    )


    title = Column(
        String(200)
    )


    create_time = Column(
        DateTime,
        default=datetime.now
    )



class Message(Base):

    __tablename__ = "messages"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    session_id = Column(
        String(100),
        index=True
    )


    role = Column(
        String(20)
    )


    content = Column(
        Text
    )


    create_time = Column(
        DateTime,
        default=datetime.now
    )
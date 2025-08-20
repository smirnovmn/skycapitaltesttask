from sqlalchemy import Column, Integer, Text, ForeignKey

from app.core.db import Base


class Task(Base):
    __tablename__ = 'task'
    user_id = Column(Integer, ForeignKey('user.id'), nullable=False)
    name = Column(Text, nullable=False)
    description = Column(Text, nullable=True)
    status = Column(Text, nullable=True)

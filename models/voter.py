from sqlalchemy import Column, Integer, String, Boolean
from database.session import Base
from sqlalchemy.orm import relationship

class Voter(Base):
    __tablename__ = "voters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    has_voted = Column(Boolean, default=False)

    votes = relationship("Vote", back_populates="voter")

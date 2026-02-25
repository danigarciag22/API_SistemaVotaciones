from sqlalchemy import Column, Integer, String
from database.session import Base
from sqlalchemy.orm import relationship

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)  # Añadido para validar contra Voter
    party = Column(String, nullable=True)
    votes_count = Column(Integer, default=0, name="votes")  # "votes" is specified in requirements

    votes = relationship("Vote", back_populates="candidate")

from sqlalchemy import Column, Integer, ForeignKey
from database.session import Base
from sqlalchemy.orm import relationship

class Vote(Base):
    __tablename__ = "votes"

    id = Column(Integer, primary_key=True, index=True)
    voter_id = Column(Integer, ForeignKey("voters.id"), nullable=False, unique=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"), nullable=False)

    voter = relationship("Voter", back_populates="votes")
    candidate = relationship("Candidate", back_populates="votes")

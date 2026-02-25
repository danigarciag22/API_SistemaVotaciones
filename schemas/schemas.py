from pydantic import BaseModel, EmailStr
from typing import Optional

class VoterBase(BaseModel):
    name: str
    email: EmailStr

class VoterCreate(VoterBase):
    pass

class Voter(VoterBase):
    id: int
    has_voted: bool

    class Config:
        from_attributes = True

class CandidateBase(BaseModel):
    name: str
    email: EmailStr
    party: Optional[str] = None

class CandidateCreate(CandidateBase):
    pass

class Candidate(CandidateBase):
    id: int
    votes_count: int

    class Config:
        from_attributes = True

class VoteCreate(BaseModel):
    voter_id: int
    candidate_id: int

class Vote(VoteCreate):
    id: int

    class Config:
        from_attributes = True

class Statistics(BaseModel):
    total_voters: int
    candidate_results: list[dict]

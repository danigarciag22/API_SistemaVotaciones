from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.session import get_db
from models import vote as models_vote, candidate as models_candidate, voter as models_voter
from schemas import schemas

router = APIRouter(prefix="/votes", tags=["Votes"])

@router.post("/", response_model=schemas.Vote)
def create_vote(vote: schemas.VoteCreate, db: Session = Depends(get_db)):
    # Validate existence of candidate
    candidate = db.query(models_candidate.Candidate).with_for_update().filter(models_candidate.Candidate.id == vote.candidate_id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidato no encontrado")
        
    # Validate existence of voter
    voter = db.query(models_voter.Voter).with_for_update().filter(models_voter.Voter.id == vote.voter_id).first()
    if not voter:
        raise HTTPException(status_code=404, detail="Votante no encontrado")
        
    if voter.has_voted:
        # According to standard behavior, processing unprocessable entity
        raise HTTPException(status_code=400, detail="El votante ya ha emitido su voto")
        
    try:
        new_vote = models_vote.Vote(voter_id=vote.voter_id, candidate_id=vote.candidate_id)
        db.add(new_vote)
        
        # Incrementar votos y marcar como votado (atómico dentro de transaccion postgresql)
        voter.has_voted = True
        candidate.votes_count += 1
        
        db.commit()
        db.refresh(new_vote)
        return new_vote
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=422, detail=str(e))

@router.get("/", response_model=list[schemas.Vote])
def get_votes(db: Session = Depends(get_db)):
    return db.query(models_vote.Vote).all()

@router.get("/statistics")
def get_statistics(db: Session = Depends(get_db)):
    total_voted = db.query(models_voter.Voter).filter(models_voter.Voter.has_voted == True).count()
    candidates = db.query(models_candidate.Candidate).all()
    
    results = []
    for candidate in candidates:
        percentage = (candidate.votes_count / total_voted * 100) if total_voted > 0 else 0
        results.append({
            "candidate_id": candidate.id,
            "name": candidate.name,
            "party": candidate.party,
            "votes": candidate.votes_count,
            "percentage": round(percentage, 2)
        })
        
    return {
        "total_voted": total_voted,
        "results": results
    }

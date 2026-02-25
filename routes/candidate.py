from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.session import get_db
from models import candidate as models_candidate, voter as models_voter
from schemas import schemas

router = APIRouter(prefix="/candidates", tags=["Candidates"])

@router.post("/", response_model=schemas.Candidate)
def create_candidate(candidate: schemas.CandidateCreate, db: Session = Depends(get_db)):
    # Check if email is registered as a Voter
    if db.query(models_voter.Voter).filter(models_voter.Voter.email == candidate.email).first():
        raise HTTPException(status_code=400, detail="El email ya está registrado como votante")
    
    # Check if email is already registered as a Candidate
    if db.query(models_candidate.Candidate).filter(models_candidate.Candidate.email == candidate.email).first():
        raise HTTPException(status_code=400, detail="El email ya está registrado como candidato")
    
    new_candidate = models_candidate.Candidate(name=candidate.name, email=candidate.email, party=candidate.party)
    db.add(new_candidate)
    db.commit()
    db.refresh(new_candidate)
    return new_candidate

@router.get("/", response_model=list[schemas.Candidate])
def get_candidates(db: Session = Depends(get_db)):
    return db.query(models_candidate.Candidate).all()

@router.get("/{id}", response_model=schemas.Candidate)
def get_candidate(id: int, db: Session = Depends(get_db)):
    candidate = db.query(models_candidate.Candidate).filter(models_candidate.Candidate.id == id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidato no encontrado")
    return candidate

@router.delete("/{id}", status_code=204)
def delete_candidate(id: int, db: Session = Depends(get_db)):
    candidate = db.query(models_candidate.Candidate).filter(models_candidate.Candidate.id == id).first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidato no encontrado")
    
    db.delete(candidate)
    db.commit()
    return

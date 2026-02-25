from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.session import get_db
from models import voter as models_voter, candidate as models_candidate
from schemas import schemas

router = APIRouter(prefix="/voters", tags=["Voters"])

@router.post("/", response_model=schemas.Voter)
def create_voter(voter: schemas.VoterCreate, db: Session = Depends(get_db)):
    # Check if email is registered as a Candidate
    if db.query(models_candidate.Candidate).filter(models_candidate.Candidate.email == voter.email).first():
        raise HTTPException(status_code=400, detail="El email ya está registrado como candidato")
    
    # Check if email is already registered as a Voter
    if db.query(models_voter.Voter).filter(models_voter.Voter.email == voter.email).first():
        raise HTTPException(status_code=400, detail="El email ya está registrado como votante")
    
    new_voter = models_voter.Voter(name=voter.name, email=voter.email)
    db.add(new_voter)
    db.commit()
    db.refresh(new_voter)
    return new_voter

@router.get("/", response_model=list[schemas.Voter])
def get_voters(db: Session = Depends(get_db)):
    return db.query(models_voter.Voter).all()

@router.get("/{id}", response_model=schemas.Voter)
def get_voter(id: int, db: Session = Depends(get_db)):
    voter = db.query(models_voter.Voter).filter(models_voter.Voter.id == id).first()
    if not voter:
        raise HTTPException(status_code=404, detail="Votante no encontrado")
    return voter

@router.delete("/{id}", status_code=204)
def delete_voter(id: int, db: Session = Depends(get_db)):
    voter = db.query(models_voter.Voter).filter(models_voter.Voter.id == id).first()
    if not voter:
        raise HTTPException(status_code=404, detail="Votante no encontrado")
    
    db.delete(voter)
    db.commit()
    return

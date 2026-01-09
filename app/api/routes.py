from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.ticket import Ticket
from app.services.classifier import classify_ticket
from app.services.llm import generate_response
from app.database.connection import SessionLocal
from app.database.models import TicketModel
from app.services.logger import logger

router = APIRouter(prefix="/tickets", tags=["Tickets"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_ticket(ticket: Ticket, db: Session = Depends(get_db)):
    category = classify_ticket(ticket.message)
    response, used_ai = generate_response(ticket.message, category)

    record = TicketModel(
        category=category,
        response=response,
        used_ai=used_ai
    )
    db.add(record)
    db.commit()

    logger.info(f"Ticket criado | categoria={category} | ia={used_ai}")

    return {"categoria": category, "resposta": response}

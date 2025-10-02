from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime

events = [
    {"id": 1, "name": "Концерт", "total_seats": 5},
    {"id": 2, "name": "Выставка", "total_seats": 3}
]

bookings = []

app = FastAPI()

# Схема запроса
class BookingRequest(BaseModel):
    event_id: int
    user_id: str

@app.post("/api/bookings/reserve")
def reserve_seat(request: BookingRequest):

    event = next((e for e in events if e["id"] == request.event_id), None)
    if not event:
        raise HTTPException(status_code=404, detail="Событие не найдено")
    
    for b in bookings:
        if b["event_id"] == request.event_id and b["user_id"] == request.user_id:
            raise HTTPException(status_code=400, detail="Вы уже забронировали место")
    
    current_count = sum(1 for b in bookings if b["event_id"] == request.event_id)
    if current_count >= event["total_seats"]:
        raise HTTPException(status_code=400, detail="Мест больше нет")
    
    booking = {
        "id": len(bookings) + 1,
        "event_id": request.event_id,
        "user_id": request.user_id,
        "created_at": datetime.now().isoformat()
    }
    bookings.append(booking)
    
    return {"message": "Бронирование успешно", "booking_id": booking["id"]}

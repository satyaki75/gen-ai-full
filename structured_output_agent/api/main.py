from fastapi import FastAPI
from pydantic import BaseModel
from services.extraction_service import extract_contact_service

app = FastAPI()


class InputText(BaseModel):
    text: str


@app.post("/extract-contact")
def extract_contact(data: InputText):

    result = extract_contact_service(data.text)

    return result
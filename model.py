from pydantic import BaseModel

class PassengerInput(BaseModel):
    Pclass:int
    Sex:int
    Age:float
    Fare:float
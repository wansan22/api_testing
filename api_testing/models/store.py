from datetime import datetime, timezone
from pydantic import BaseModel, ConfigDict, Field
from utils.fakers import random_int


class OrderModel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int = Field(default_factory=random_int)
    pet_id: int = Field(default_factory=random_int, alias="petId")
    quantity: int = Field(default=1, ge=1)
    ship_date: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000+0000"),
        alias="shipDate",
    )
    status: str = "placed"
    complete: bool = True
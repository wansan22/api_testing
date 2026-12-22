from pydantic import BaseModel, ConfigDict, Field
from utils.fakers import random_int, random_phone, random_str


class UserModel(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int = Field(default_factory=random_int)
    username: str = Field(default_factory=lambda: random_str(8, "u_"))
    first_name: str = Field(default_factory=lambda: random_str(6, "Name_"), alias="firstName")
    last_name: str = Field(default_factory=lambda: random_str(6, "Last_"), alias="lastName")
    email: str = Field(default_factory=lambda: f"{random_str(6)}@example.com")
    password: str = Field(default_factory=lambda: random_str(10, "pwd_"))
    phone: str = Field(default_factory=random_phone)
    user_status: int = Field(default=1, alias="userStatus")
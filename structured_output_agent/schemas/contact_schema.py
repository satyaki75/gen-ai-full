from pydantic import BaseModel, Field


class ContactInfo(BaseModel):
    """
    Structured output schema for extracted contact information
    """

    name: str = Field(
        description="Full name of the person"
    )

    email: str = Field(
        description="Email address of the person"
    )

    phone: str = Field(
        description="Phone number of the person"
    )
"""Patient vital signs data model."""
from pydantic import BaseModel, Field


class Vitals(BaseModel):
    """Real-time patient vital signs from ICU sensor."""
    heart_rate: int = Field(..., ge=40, le=200, description="Beats per minute")
    spo2: int = Field(..., ge=80, le=100, description="Arterial oxygen saturation (%)")
    temperature: float = Field(..., ge=35.0, le=40.0, description="Body temperature (°C)")
    timestamp: int = Field(..., description="Unix timestamp in milliseconds")

    class Config:
        json_schema_extra = {
            "example": {
                "heart_rate": 75,
                "spo2": 98,
                "temperature": 36.6,
                "timestamp": 1712505600000
            }
        }

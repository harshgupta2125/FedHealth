"""IoT Edge Node (ESP32) data model."""
from pydantic import BaseModel, Field
from typing import Literal


class NodeInfo(BaseModel):
    """Metadata for active hospital edge computing nodes."""
    node_id: str = Field(..., description="Unique sensor identifier (e.g., ICU-BED-01)")
    status: Literal["ONLINE", "OFFLINE", "TRAINING_ML", "ERROR"] = Field(
        ..., 
        description="Current operational status"
    )
    uptime_hours: float = Field(..., ge=0, description="Hours since last restart")
    firmware_version: str = Field(..., description="Deployed firmware version")

    class Config:
        json_schema_extra = {
            "example": {
                "node_id": "ICU-BED-01",
                "status": "ONLINE",
                "uptime_hours": 48.5,
                "firmware_version": "v1.2.4"
            }
        }

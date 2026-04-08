"""Domain 1: Telemetry - Patient vital signs data pipeline."""
import time
from fastapi import APIRouter
from typing import Dict, Any

from app.models.vitals import Vitals
from app.utils.database import VitalsDatabase

router = APIRouter(prefix="/api/v1/telemetry", tags=["Telemetry Data"])


@router.post("/ingest")
def receive_hardware_data(data: Vitals) -> Dict[str, Any]:
    """
    Ingestion endpoint for physical ESP32 edge nodes.
    
    Hospital IoT sensors POST raw biometric data here. This becomes
    the single source of truth for the frontend. Data persists in-memory
    until the next hardware update. In production, this triggers encryption,
    validation, database persistence, and ML pipelines.
    
    Args:
        data: Patient vitals received from hardware sensor.
    
    Returns:
        Dict: Success status and confirmation message.
    """
    # Capture server-side timestamp for clock synchronization
    server_timestamp = int(time.time() * 1000)
    
    # Save hardware data to in-memory database
    VitalsDatabase.save_vitals(
        heart_rate=data.heart_rate,
        spo2=data.spo2,
        temperature=data.temperature,
        timestamp=server_timestamp
    )
    
    return {
        "status": "success",
        "message": "Hardware data ingested. Database updated.",
        "server_timestamp": server_timestamp
    }


@router.get("/latest", response_model=Vitals)
def get_live_vitals() -> Vitals:
    """
    Real-time vital signs endpoint polled by React dashboard.
    
    Returns the latest patient vital signs from the in-memory database.
    If no hardware has connected yet, returns a safe fallback.
    Called every 500ms by Recharts graphs on the frontend.
    
    Returns:
        Vitals: Current heart_rate, spo2, temperature, and millisecond timestamp.
    """
    # Check if any hardware has connected
    if not VitalsDatabase.has_data():
        # Fallback: return zeros with current timestamp
        return Vitals(
            heart_rate=0,
            spo2=0,
            temperature=0.0,
            timestamp=int(time.time() * 1000)
        )
    
    # Return the latest data from database
    vitals_data = VitalsDatabase.get_vitals()
    return Vitals(**vitals_data)

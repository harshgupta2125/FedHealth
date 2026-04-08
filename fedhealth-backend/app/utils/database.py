"""In-memory database for real-time vitals storage."""
from typing import Dict, Any


class VitalsDatabase:
    """
    Ultra-fast in-memory database for patient vitals.
    
    When ESP32 hardware (or simulator) sends data via POST,
    it is stored here. When the React frontend polls GET,
    it reads from this database.
    
    In production, replace this with SQLite/PostgreSQL.
    """
    
    _state: Dict[str, Any] = {
        "heart_rate": 0,
        "spo2": 0,
        "temperature": 0.0,
        "timestamp": 0,
    }
    
    @classmethod
    def save_vitals(cls, heart_rate: int, spo2: int, temperature: float, timestamp: int) -> None:
        """
        Save incoming hardware vitals to the in-memory database.
        
        Args:
            heart_rate: Beats per minute (40-200).
            spo2: Arterial oxygen saturation (80-100%).
            temperature: Body temperature in Celsius (35.0-40.0).
            timestamp: Unix timestamp in milliseconds.
        """
        cls._state["heart_rate"] = heart_rate
        cls._state["spo2"] = spo2
        cls._state["temperature"] = temperature
        cls._state["timestamp"] = timestamp
    
    @classmethod
    def get_vitals(cls) -> Dict[str, Any]:
        """
        Retrieve the latest stored vitals from the database.
        
        Returns:
            Dict: Current vitals state.
        """
        return cls._state.copy()
    
    @classmethod
    def has_data(cls) -> bool:
        """
        Check if any hardware has connected and sent data.
        
        Returns:
            bool: True if timestamp > 0 (hardware has written).
        """
        return cls._state["timestamp"] > 0
    
    @classmethod
    def reset(cls) -> None:
        """Reset database to initial state."""
        cls._state = {
            "heart_rate": 0,
            "spo2": 0,
            "temperature": 0.0,
            "timestamp": 0,
        }

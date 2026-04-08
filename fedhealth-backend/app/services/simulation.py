"""Simulation service for generating realistic biological data."""
import math
import random
import time
from typing import Dict, Any

from app.models.vitals import Vitals
from app.utils.constants import (
    BASE_HEART_RATE,
    BASE_SPO2,
    BASE_TEMPERATURE,
    HEART_RATE_AMPLITUDE,
    HEART_RATE_ANOMALY_PROBABILITY,
    HEART_RATE_ANOMALY_SPIKE,
    HEART_RATE_MIN,
    HEART_RATE_MAX,
    SPO2_MIN,
    SPO2_MAX,
    TEMPERATURE_MIN,
    TEMPERATURE_MAX,
)


class SimulationService:
    """
    Generates highly realistic, continuously fluctuating biological vitals.
    
    Uses sinusoidal waveforms, random noise, and probabilistic anomalies
    to simulate authentic ICU monitoring data suitable for enterprise dashboards.
    """
    
    _state: Dict[str, Any] = {
        "base_hr": BASE_HEART_RATE,
        "base_spo2": BASE_SPO2,
        "base_temp": BASE_TEMPERATURE,
        "time_step": 0.0,
    }
    
    @classmethod
    def reset_state(cls) -> None:
        """Reset simulation state to initial conditions."""
        cls._state["time_step"] = 0.0
    
    @classmethod
    def generate_vitals(cls) -> Vitals:
        """
        Generate realistic patient vital signs.
        
        Biologically plausible parameters:
        - Heart Rate: sinusoidal base + random noise + 5% anomaly spike
        - SpO2: subtle oscillation + physiological constraints
        - Temperature: gradual drift within homeostatic range
        - Timestamp: millisecond Unix timestamp for frontend synchronization
        
        Returns:
            Vitals: Generated vital signs object.
        """
        # Increment time step to drive continuous waveform evolution
        cls._state["time_step"] += 0.1
        
        # ============================================================================
        # HEART RATE GENERATION
        # ============================================================================
        # Sinusoidal modulation around baseline represents natural cardiac oscillation
        heart_rate_variation = math.sin(cls._state["time_step"] * 0.5) * HEART_RATE_AMPLITUDE
        heart_rate = cls._state["base_hr"] + heart_rate_variation
        
        # Simulate 5% probability of sudden cardiac anomaly (tachycardia spike)
        # Mimics real ICU alarm conditions: arrhythmia, tachycardia events
        if random.random() < HEART_RATE_ANOMALY_PROBABILITY:
            anomaly_spike = random.randint(*HEART_RATE_ANOMALY_SPIKE)
            heart_rate += anomaly_spike
        
        # Clamp to physiologically plausible range
        heart_rate = int(max(HEART_RATE_MIN, min(heart_rate, HEART_RATE_MAX)))
        
        # ============================================================================
        # SPO2 GENERATION
        # ============================================================================
        # Arterial oxygen saturation with subtle, phase-shifted oscillation
        spo2_variation = math.sin(cls._state["time_step"] * 0.3 + math.pi / 4) * 2
        spo2 = cls._state["base_spo2"] + spo2_variation
        # Clamp SpO2 to valid range
        spo2 = int(max(SPO2_MIN, min(spo2, SPO2_MAX)))
        
        # ============================================================================
        # TEMPERATURE GENERATION
        # ============================================================================
        # Body temperature with gradual, natural fluctuations (slow oscillation)
        temp_variation = math.sin(cls._state["time_step"] * 0.2 + math.pi / 2) * 0.3
        temperature = cls._state["base_temp"] + temp_variation
        # Clamp to physiologically relevant range
        temperature = max(TEMPERATURE_MIN, min(temperature, TEMPERATURE_MAX))
        
        # ============================================================================
        # TIMESTAMP GENERATION
        # ============================================================================
        # Unix timestamp in milliseconds for JavaScript frontend synchronization
        timestamp = int(time.time() * 1000)
        
        return Vitals(
            heart_rate=heart_rate,
            spo2=spo2,
            temperature=round(temperature, 2),
            timestamp=timestamp,
        )

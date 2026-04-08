"""
FedHealth ESP32 Hardware Simulator
===================================
Mimics the exact behavior of the C++ firmware running on the physical ESP32 edge node.
When you plug in the MakerBazar board, it will do exactly what this script does.

This simulator proves the backend architecture is hardware-ready BEFORE the device arrives.
"""

import time
import math
import random
import requests

# ============================================================================
# CONFIGURATION
# ============================================================================
API_URL = "http://127.0.0.1:8000/api/v1/telemetry/ingest"
SENSOR_READ_INTERVAL = 2  # seconds

# ============================================================================
# HARDWARE BOOT SEQUENCE
# ============================================================================
print("🔌 [ESP32] ========================================")
print("🔌 [ESP32] Booting FedHealth Edge Node v1.2.4")
print("🔌 [ESP32] ========================================")
time.sleep(1)

print("📡 [WIFI] Initializing Wi-Fi module...")
time.sleep(0.5)

print("📡 [WIFI] Connected to network. IP: 192.168.1.42")
time.sleep(0.5)

print("🧠 [SYSTEM] Initializing onboard sensors...")
print("   ├─ MAX30102 pulse oximeter... Ready ✓")
print("   ├─ DS18B20 temperature probe... Ready ✓")
print("   └─ System clock... Ready ✓")
time.sleep(1)

print("🔍 [DISCOVERY] Scanning for FedHealth Gateway...")
time.sleep(0.5)

print(f"🔗 [GATEWAY] Found server at {API_URL}")
time.sleep(1)

print("\n✅ Hardware boot complete. Entering sensor polling loop...\n")

# ============================================================================
# MAIN SENSOR LOOP (mimics C++ void loop())
# ============================================================================

time_step = 0.0
read_count = 0

try:
    while True:
        time_step += 0.5
        read_count += 1
        
        # =====================================================================
        # SIMULATE SENSOR READINGS
        # =====================================================================
        # MAX30102: Heart rate with realistic waveform + random noise
        heart_rate = int(75 + math.sin(time_step) * 3 + random.uniform(-1, 1))
        
        # Rare anomaly spike (5% probability) - simulates arrhythmia
        if random.random() < 0.05:
            anomaly_spike = random.randint(20, 30)
            heart_rate += anomaly_spike
            print(f"   ⚠️  ANOMALY DETECTED: HR spike +{anomaly_spike} BPM")
        
        # Clamp to valid range
        heart_rate = max(40, min(heart_rate, 200))
        
        # DS18B20: Body temperature with subtle drift
        temperature = round(36.6 + random.uniform(-0.1, 0.1), 1)
        
        # Compute SpO2 from MAX30102 (simulated)
        spo2 = random.choice([97, 98, 99])
        
        # =====================================================================
        # PREPARE PAYLOAD (exactly as ESP32 will send it)
        # =====================================================================
        payload = {
            "heart_rate": heart_rate,
            "spo2": spo2,
            "temperature": temperature,
            "timestamp": 0  # Backend will assign server-side timestamp
        }
        
        # =====================================================================
        # TRANSMIT TO GATEWAY
        # =====================================================================
        try:
            response = requests.post(API_URL, json=payload, timeout=5)
            
            # Pretty-print the result
            status_emoji = "✓" if response.status_code == 200 else "✗"
            print(
                f"[DATA-{read_count:03d}] {status_emoji} HR:{payload['heart_rate']:3d} bpm | "
                f"SpO2:{payload['spo2']:3d}% | Temp:{payload['temperature']:5.1f}°C | "
                f"Server: {response.status_code} {response.json().get('message', 'OK')}"
            )
            
        except requests.exceptions.ConnectionError:
            print(
                f"[DATA-{read_count:03d}] ✗ HR:{payload['heart_rate']:3d} bpm | "
                f"SpO2:{payload['spo2']:3d}% | Temp:{payload['temperature']:5.1f}°C | "
                f"❌ CONNECTION FAILED - Gateway unreachable"
            )
        except requests.exceptions.Timeout:
            print(
                f"[DATA-{read_count:03d}] ✗ HR:{payload['heart_rate']:3d} bpm | "
                f"SpO2:{payload['spo2']:3d}% | Temp:{payload['temperature']:5.1f}°C | "
                f"⏱️ REQUEST TIMEOUT"
            )
        except Exception as e:
            print(
                f"[DATA-{read_count:03d}] ✗ HR:{payload['heart_rate']:3d} bpm | "
                f"SpO2:{payload['spo2']:3d}% | Temp:{payload['temperature']:5.1f}°C | "
                f"⚠️ Error: {str(e)}"
            )
        
        # Wait for next sensor read cycle
        time.sleep(SENSOR_READ_INTERVAL)

except KeyboardInterrupt:
    print("\n\n🛑 [ESP32] Received shutdown signal. Graceful exit.")
    print("📊 [STATS] Total reads transmitted:", read_count)
    print("🔌 [ESP32] Hardware simulator offline.\n")

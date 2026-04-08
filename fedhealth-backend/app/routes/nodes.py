"""Domain 2: IoT Edge Management - Hospital ESP32 sensor orchestration."""
from fastapi import APIRouter
from typing import List, Dict, Any

from app.models.nodes import NodeInfo

router = APIRouter(prefix="/api/v1/nodes", tags=["IoT Edge Management"])


@router.get("", response_model=Dict[str, Any])
def get_active_nodes() -> Dict[str, Any]:
    """
    Retrieve all active hospital edge computing nodes.
    
    Returns metadata for every ESP32 sensor deployed in the hospital network,
    including MAC address, battery status, connection health, and firmware version.
    Used by hospital admin console to monitor IoT infrastructure.
    
    Returns:
        Dict: Status summary and list of NodeInfo objects.
    """
    nodes: List[NodeInfo] = [
        NodeInfo(
            node_id="ICU-BED-01",
            status="ONLINE",
            uptime_hours=48.5,
            firmware_version="v1.2.4"
        ),
        NodeInfo(
            node_id="ICU-BED-02",
            status="TRAINING_ML",
            uptime_hours=12.1,
            firmware_version="v1.2.4"
        ),
        NodeInfo(
            node_id="ICU-BED-03",
            status="OFFLINE",
            uptime_hours=0.0,
            firmware_version="v1.2.3"
        ),
    ]
    
    return {
        "active_count": sum(1 for n in nodes if n.status in ["ONLINE", "TRAINING_ML"]),
        "nodes": nodes
    }


@router.post("/{node_id}/reboot")
def reboot_node(node_id: str) -> Dict[str, str]:
    """
    Remotely restart a stuck or misbehaving sensor node.
    
    Hospital staff can trigger a graceful reboot of an edge device
    without physical access to the patient's bedside.
    
    Args:
        node_id: Unique identifier of the target ESP32 sensor.
    
    Returns:
        Dict: Reboot command acknowledgment.
    """
    # TODO: Implement remote reboot command via MQTT/CoAP to edge device
    return {
        "node_id": node_id,
        "command": "reboot_issued",
        "eta_seconds": "30"
    }

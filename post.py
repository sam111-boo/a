import requests

url = "http://127.0.0.1:8001/"
payload_maintenance= {
    "worker_id": 123,
    "machine_id": "MX-200",
    "task_done": "Replaced belt and tested operation",
    "parts_used": ["belt-001", "screw-12"]
}

"""payload_safety= {
    "inspector_id": "insp-001",
    "location": "Plant A - Line 3",
    "hazard_type": "Electrical",
    "severity": "High",
    "immediate_action": "Isolated power and tagged out"
}

payload_logistics= {
    "driver_id": "drv-123",
    "action": "Delivered materials",
    "material_description": "50 bags of cement",
    "project_code": "PRJ-456",
    "vehicle_id": "VEH-789"
}

"""

response = requests.post(url+"maintenance", json=payload_maintenance)
"""response1 = requests.post(url+"safety", json=payload_safety)
response2 = requests.post(url+"logistics", json=payload_logistics)"""
print(response.status_code)
print(response.json())
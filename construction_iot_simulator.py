import time
import random
import json
from azure.iot.device import IoTHubDeviceClient, Message

# Azure IoT Hub device connection string
CONNECTION_STRING = "HostName=ConstructionIoTHubalfi1234.azure-devices.net;DeviceId=construction-edge-device;SharedAccessKey=ZuQsEMVgPToRpgheSwWnPExa/t804mNCP9jElRvzPsw="

device_client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)

# ========= Simulated Biometric Sensor Data =========
def generate_biometric_data():
    return {
        "HEARTBEAT": random.randint(50, 120),  # bpm
        "BLOOD_PRESSURE": f"{random.randint(100, 150)}/{random.randint(60, 100)}",  # mmHg
        "BODY_TEMPERATURE": round(random.uniform(36.0, 39.0), 1),  # Celsius
        "OXYGEN_SATURATION": random.randint(90, 100),  # %
        "STRESS_LEVEL": random.randint(1, 10),  # scale 1-10
        "FATIGUE_LEVEL": random.randint(1, 10)  # scale 1-10
    }

# Simulate preprocessing at edge device (biometricModule)
def preprocess_biometrics(raw):
    return {
        "HEARTBEAT": raw["HEARTBEAT"],
        "SYSTOLIC": int(raw["BLOOD_PRESSURE"].split("/")[0]),
        "DIASTOLIC": int(raw["BLOOD_PRESSURE"].split("/")[1]),
        "BODY_TEMPERATURE": raw["BODY_TEMPERATURE"],
        "OXYGEN_SATURATION": raw["OXYGEN_SATURATION"],
        "STRESS_LEVEL": raw["STRESS_LEVEL"],
        "FATIGUE_LEVEL": raw["FATIGUE_LEVEL"]
    }

# Simulate analysis at fog layer (healthAnalysisModule)
def analyze_health(data):
    # Trigger emergency alert if critical conditions met
    emergency = (
        data["HEARTBEAT"] < 55 or data["HEARTBEAT"] > 110 or
        data["SYSTOLIC"] > 140 or data["OXYGEN_SATURATION"] < 92 or
        data["BODY_TEMPERATURE"] > 38.5 or
        data["STRESS_LEVEL"] > 8 or data["FATIGUE_LEVEL"] > 8
    )
    # Normal notification condition
    notify = data["STRESS_LEVEL"] > 5 or data["FATIGUE_LEVEL"] > 5

    return {
        **data,
        "EMERGENCY_ALERT": emergency,
        "HEALTH_NOTIFICATION": notify,
        "analysis_delay_ms": round(random.uniform(298.5, 340.8), 2)  # from iFogSim loop delays
    }

# ========= Azure IoT Integration =========

def send_startup_metadata():
    properties = {
        "device": "construction-edge-device",
        "location": "Site-Alpha-Zone-3",
        "type": "Biometric-Monitoring-Node"
    }
    msg = Message(json.dumps(properties))
    msg.custom_properties["startup"] = "true"
    device_client.send_message(msg)
    print("✅ Sent device startup metadata to Azure IoT Hub.")

def receive_twin_updates():
    def twin_patch_handler(patch):
        print(f"🧠 Desired properties updated from cloud: {patch}")
    device_client.on_twin_desired_properties_patch_received = twin_patch_handler

def on_c2d_message_received(message):
    print(f"📩 Cloud-to-Device message received: {message.data.decode()}")

# ========= Main Telemetry Loop =========

def send_telemetry():
    print("📡 Sending telemetry from construction site edge device...")
    while True:
        raw_data = generate_biometric_data()
        print(f"\n🟦 Raw Biometric Data: {raw_data}")

        preprocessed = preprocess_biometrics(raw_data)
        print(f"🟩 Preprocessed Data: {preprocessed}")

        analyzed = analyze_health(preprocessed)
        print(f"🧠 Analyzed Output: {analyzed}")

        msg = Message(json.dumps(analyzed))
        msg.custom_properties["EMERGENCY_ALERT"] = str(analyzed["EMERGENCY_ALERT"])
        msg.custom_properties["HEALTH_NOTIFICATION"] = str(analyzed["HEALTH_NOTIFICATION"])
        device_client.send_message(msg)
        print("📤 Sent telemetry to Azure IoT Hub.")

        time.sleep(5)

# ========= Main Execution =========

if __name__ == "__main__":
    try:
        print("🚀 Starting Edge Device for Construction Biometric Monitoring...")
        send_startup_metadata()
        receive_twin_updates()
        device_client.on_message_received = on_c2d_message_received
        send_telemetry()
    except KeyboardInterrupt:
        print("🛑 Simulation interrupted by user.")
    finally:
        device_client.shutdown()
        print("🔌 Device disconnected from Azure IoT Hub.")

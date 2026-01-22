import json
from datetime import datetime, timezone


def iso_to_ms(iso_time: str) -> int:
    """
    Convert ISO datetime string to Unix epoch milliseconds.
    Example: "2023-11-14T22:13:20.123Z" -> 1700000000123
    """
    if iso_time.endswith("Z"):
        iso_time = iso_time[:-1] + "+00:00"

    dt = datetime.fromisoformat(iso_time)

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)

    return int(dt.timestamp() * 1000)


def unify_message(message: dict) -> dict:
    """
    Convert input message from either format into unified output format.
    Output keys must match:
    device_id, event, timestamp, telemetry
    """

    # Detect format type based on keys
    # Format A: device_id, event, timestamp(ms), telemetry
    if "device_id" in message:
        return {
            "device_id": message["device_id"],
            "event": message["event"],
            "timestamp": int(message["timestamp"]),
            "telemetry": message["telemetry"]
        }

    # Format B: deviceId, name, time(ISO), data
    if "deviceId" in message:
        return {
            "device_id": message["deviceId"],
            "event": message["name"],
            "timestamp": iso_to_ms(message["time"]),
            "telemetry": message["data"]
        }

    raise ValueError("Unknown message format")


def read_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    msg1 = read_json("data-1.json")
    msg2 = read_json("data-2.json")

    unified1 = unify_message(msg1)
    unified2 = unify_message(msg2)

    print("Unified from data-1.json:\n", json.dumps(unified1, indent=2))
    print("\nUnified from data-2.json:\n", json.dumps(unified2, indent=2))


if __name__ == "__main__":
    main()

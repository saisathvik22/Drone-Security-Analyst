
def process_telemetry(row):
    return {
        "location": row["location"],
        "altitude": row["altitude"],
        "time": row["time"]
    }

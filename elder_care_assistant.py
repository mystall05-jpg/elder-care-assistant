class ElderCareAssistant:
    def monitor_health(self, user_id, metric):
        readings = {
            "heart_rate": 72,
            "blood_pressure": "120/80",
            "temperature": 98.6,
        }
        return readings.get(metric, "unknown")

    def connect_caregivers(self, user_id, urgency):
        if urgency in ["emergency", "specialist"]:
            return "connected"
        return "pending"

    def schedule_appointments(self, user_id, date, time):
        return "scheduled"

if __name__ == "__main__":
    app = ElderCareAssistant()
    print(app.monitor_health("user_123", "heart_rate"))
    print(app.monitor_health("user_456", "blood_pressure"))
    print(app.connect_caregivers("user_123", "emergency"))
    print(app.schedule_appointments("user_123", "2023-10-01", "10:00"))

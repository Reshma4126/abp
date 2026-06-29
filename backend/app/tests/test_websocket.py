def test_websocket_receives_broadcast_after_update(client):
    with client.websocket_connect("/ws/abp") as websocket:
        first = websocket.receive_json()
        assert first["type"] == "abp_waveform"

        update = client.post("/api/abp/update", json={"sys": 140, "dia": 90, "hr": 88})
        assert update.status_code == 200

        next_message = websocket.receive_json()
        assert next_message["type"] == "abp_waveform"
        state = next_message["payload"]["patient_state"]
        assert state["systolic_pressure"] == 140
        assert state["diastolic_pressure"] == 90
        assert state["heart_rate"] == 88

def test_post_update_returns_200_and_waveform(client):
    response = client.post("/api/abp/update", json={"sys": 120, "dia": 80, "hr": 72})

    assert response.status_code == 200
    payload = response.json()
    assert "samples" in payload
    assert len(payload["samples"]) > 0
    assert payload["patient_state"]["systolic_pressure"] == 120
    assert payload["patient_state"]["diastolic_pressure"] == 80
    assert payload["patient_state"]["heart_rate"] == 72


def test_get_waveform_returns_samples(client):
    response = client.get("/api/abp/waveform")

    assert response.status_code == 200
    payload = response.json()
    assert "samples" in payload
    assert isinstance(payload["samples"], list)
    assert len(payload["samples"]) > 0


def test_invalid_input_returns_400(client):
    response = client.post("/api/abp/update", json={"sys": 60, "dia": 80, "hr": 72})
    assert response.status_code == 400


def test_missing_required_fields_return_400(client):
    response = client.post("/api/abp/update", json={"sys": 120, "dia": 80})
    assert response.status_code == 400


def test_patient_state_routes_round_trip(client):
    update_response = client.post(
        "/patient/state",
        json={
            "heart_rate": 90,
            "systolic_pressure": 130,
            "diastolic_pressure": 85,
            "respiratory_rate": 18,
            "rhythm": "sinus_tachycardia",
        },
    )

    assert update_response.status_code == 200
    payload = update_response.json()
    assert payload["heart_rate"] == 90
    assert payload["systolic_pressure"] == 130
    assert payload["respiratory_rate"] == 18
    assert payload["rhythm"] == "sinus_tachycardia"

    get_response = client.get("/patient/state")
    assert get_response.status_code == 200
    assert get_response.json()["heart_rate"] == 90
    assert get_response.json()["systolic_pressure"] == 130


def test_waveform_abp_endpoint_returns_configuration(client):
    response = client.get("/waveform/abp")

    assert response.status_code == 200
    payload = response.json()
    assert "samples" in payload
    assert isinstance(payload["samples"], list)
    assert len(payload["samples"]) > 0
    assert payload["patient_state"]["heart_rate"] >= 0

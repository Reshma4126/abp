from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.schemas.abp import (
    ABPUpdateRequest,
    GenerateRequest,
    GenerateResponse,
    PatientStateResponse,
    WaveformResponse,
)
from app.engine.patient_state import patient_state
from app.services.ws_hub import ws_hub

router = APIRouter(tags=["ABP"])


@router.post("/api/abp/update", response_model=WaveformResponse)
async def update_abp(payload: ABPUpdateRequest) -> WaveformResponse:
    patient_state.set_target(
        systolic_pressure=payload.systolic_pressure,
        diastolic_pressure=payload.diastolic_pressure,
        heart_rate=payload.heart_rate,
    )
    # We can just return a dummy or current state response, as the actual stream happens over WS
    curr = patient_state.current
    return WaveformResponse(
        sampling_hz=500,
        duration_seconds=0,
        samples=[],
        patient_state=PatientStateResponse(
            systolic_pressure=curr.systolic_pressure,
            diastolic_pressure=curr.diastolic_pressure,
            heart_rate=curr.heart_rate,
            respiratory_rate=curr.respiratory_rate,
            mean_arterial_pressure=(curr.systolic_pressure + 2 * curr.diastolic_pressure) / 3.0,
        )
    )


@router.get("/api/abp/state", response_model=PatientStateResponse)
def get_state() -> PatientStateResponse:
    curr = patient_state.current
    return PatientStateResponse(
        systolic_pressure=curr.systolic_pressure,
        diastolic_pressure=curr.diastolic_pressure,
        heart_rate=curr.heart_rate,
        respiratory_rate=curr.respiratory_rate,
        mean_arterial_pressure=(curr.systolic_pressure + 2 * curr.diastolic_pressure) / 3.0,
    )


@router.websocket("/ws/abp")
async def abp_stream(websocket: WebSocket) -> None:
    await ws_hub.connect(websocket)
    try:
        # Just send a simple ping pong loop, since the simulation engine broadcasts
        while True:
            message = await websocket.receive_text()
            if message.strip().lower() == "ping":
                await websocket.send_text("pong")
    except WebSocketDisconnect:
        ws_hub.disconnect(websocket)
    except Exception:
        ws_hub.disconnect(websocket)

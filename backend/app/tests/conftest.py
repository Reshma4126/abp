from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.schemas.abp import ABPUpdateRequest
from app.services.abp_service import abp_service


@pytest.fixture(autouse=True)
def reset_patient_state() -> Generator[None, None, None]:
    abp_service.update_state(
        ABPUpdateRequest(systolic_pressure=120, diastolic_pressure=80, heart_rate=72)
    )
    yield
    abp_service.update_state(
        ABPUpdateRequest(systolic_pressure=120, diastolic_pressure=80, heart_rate=72)
    )


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    with TestClient(app) as test_client:
        yield test_client

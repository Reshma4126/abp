from pydantic import AliasChoices, BaseModel, ConfigDict, Field, model_validator


class ABPUpdateRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    systolic_pressure: float = Field(..., gt=0, validation_alias=AliasChoices("systolic_pressure", "sys"))
    diastolic_pressure: float = Field(..., gt=0, validation_alias=AliasChoices("diastolic_pressure", "dia"))
    heart_rate: float = Field(..., gt=20, le=240, validation_alias=AliasChoices("heart_rate", "hr"))

    @model_validator(mode="after")
    def validate_pressures(self) -> "ABPUpdateRequest":
        if self.systolic_pressure <= self.diastolic_pressure:
            raise ValueError("systolic_pressure must be greater than diastolic_pressure")
        return self


class ABPSample(BaseModel):
    time: float
    pressure: float


class PatientStateResponse(BaseModel):
    systolic_pressure: float
    diastolic_pressure: float
    heart_rate: float
    respiratory_rate: float
    mean_arterial_pressure: float


class WaveformResponse(BaseModel):
    sampling_hz: int
    duration_seconds: float
    samples: list[ABPSample]
    patient_state: PatientStateResponse


class GenerateRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    systolic: float = Field(..., gt=0)
    diastolic: float = Field(..., gt=0)
    heartRate: float = Field(..., gt=0)
    beatOnly: bool = Field(False)
    duration: float = Field(5.0, gt=0)
    sampleRate: int = Field(500, gt=0)

    @model_validator(mode="after")
    def validate_generate_payload(self) -> "GenerateRequest":
        if self.systolic <= self.diastolic:
            raise ValueError("systolic must be greater than diastolic")
        return self


class GenerateResponse(BaseModel):
    samples: list[float]
    time: list[float]

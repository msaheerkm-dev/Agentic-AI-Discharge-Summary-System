from pydantic import BaseModel
from typing import List, Optional


class DischargeSummary(BaseModel):

    patient_name: Optional[str] = None

    admission_date: Optional[str] = None

    discharge_date: Optional[str] = None

    principal_diagnosis: Optional[str] = None

    secondary_diagnoses: List[str] = []

    hospital_course: Optional[str] = None

    procedures: List[str] = []

    allergies: List[str] = []

    medications: List[dict] = []

    follow_up_instructions: List[str] = []

    pending_results: List[str] = []

    discharge_condition: Optional[str] = None

    safety_flags: List[str] = []

    clinician_review_required: bool = True
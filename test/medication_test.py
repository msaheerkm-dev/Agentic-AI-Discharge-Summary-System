from app.tools.medication_compare import (
    MedicationCompareTool
)

admission = [
    {"name": "Aspirin"}
]

discharge = [
    {"name": "Aspirin"},
    {"name": "Metformin"}
]

print(
    MedicationCompareTool.compare(
        admission,
        discharge
    )
)
class MedicationCompareTool:

    @staticmethod
    def compare(
        admission_meds: list,
        discharge_meds: list
    ):

        changes = []

        def normalize_meds(meds):
            return [
                (m["name"].strip().upper())
                for m in meds
                if isinstance(m, dict) and m.get("name")
                ]
        
        admission_names = set(normalize_meds(admission_meds))
        discharge_names = set(normalize_meds(discharge_meds))

        added = discharge_names - admission_names

        removed = admission_names - discharge_names

        common = admission_names.intersection(
            discharge_names
        )

        for med in added:

            changes.append({
                "medication": med,
                "change": "added"
            })

        for med in removed:

            changes.append({
                "medication": med,
                "change": "removed"
            })

        for med in common:

            changes.append({
                "medication": med,
                "change": "continued"
            })

        return changes
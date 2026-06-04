class DrugInteractionTool:

    @staticmethod
    def check(medications: list):

        warnings = []

        def normalize_med_names(medications):

            names = []

            for m in medications:

                if isinstance(m, dict):
                    name = m.get("name", "")

                else:
                    name = str(m)

                name = name.upper().strip()

                if name:
                    names.append(name)

            return set(names)


        meds = normalize_med_names(medications)

        if (
            "Warfarin" in meds
            and
            "Aspirin" in meds
        ):
            warnings.append(
                "Potential bleeding risk: Warfarin + Aspirin"
            )

        if (
            "Insulin" in meds
            and
            "Prednisone" in meds
        ):
            warnings.append(
                "Potential glucose instability"
            )

        return warnings
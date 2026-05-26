def detect_bugs(code):

    bugs = []

    if "while True" in code:

        bugs.append(
            "Possible infinite loop detected."
        )

    if "/0" in code:

        bugs.append(
            "Possible division by zero."
        )

    if len(bugs) == 0:

        bugs.append(
            "No obvious bugs detected."
        )

    return bugs
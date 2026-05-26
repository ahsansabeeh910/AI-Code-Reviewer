from radon.complexity import cc_visit


def analyze_complexity(code):

    results = cc_visit(code)

    if len(results) == 0:

        return ["No functions/classes detected."]

    output = []

    for result in results:

        output.append(
            f"{result.name} → Complexity: {result.complexity}"
        )

    return output
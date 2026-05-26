def optimization_suggestions(code):

    suggestions = []

    if ".append(" in code:

        suggestions.append(
            "Consider using list comprehensions."
        )

    if "== True" in code:

        suggestions.append(
            "Avoid explicit comparison with True."
        )

    if len(suggestions) == 0:

        suggestions.append(
            "Code appears optimized."
        )

    return suggestions
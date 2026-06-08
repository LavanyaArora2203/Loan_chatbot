def format_context(results):

    if not results:
        return "No relevant information found."

    context = ""

    for result in results:

        result_type = result["type"]
        data = result["data"]

        context += f"\n=== {result_type.upper()} ===\n"

        if isinstance(data, dict):

            for key, value in data.items():

                context += f"{key}: {value}\n"

        else:

            context += str(data)

        context += "\n"

    return context

# Verified graph context
graph_context = [
    {
        "scheme_id": "TN-002",
        "name": "Production of Foundation and Certified Seeds"
    },
    {
        "scheme_id": "TN-004",
        "name": "Distribution of Rhizobium Packets - Oilseeds"
    }
]

source_url = (
    "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="
)

# Simulate our previous incomplete LLM response
ai_response = """
Total schemes found: 1

1. Production of Foundation and Certified Seeds
"""

# Identify missing scheme names
missing_schemes = [
    record["name"]
    for record in graph_context
    if record["name"].casefold()
    not in ai_response.casefold()
]

# Calculate completeness
total = len(graph_context)
returned = total - len(missing_schemes)
completeness = (returned / total) * 100

print("--- OUTPUT VALIDATION ---")
print("Expected schemes:", total)
print("Returned schemes:", returned)
print(f"Completeness: {completeness:.0f}%")

if missing_schemes:
    print("Guardrail status: FAILED")

    for name in missing_schemes:
        print("Missing scheme:", name)

    # Generate a reliable fallback
    print("\n--- SAFE FALLBACK ANSWER ---")
    print(f"Total schemes found: {total}")

    for index, record in enumerate(graph_context, 1):
        print(f"{index}. {record['name']}")

    print("\nEligibility and benefits are not available")
    print("in the current dataset.")
    print("Official source:", source_url)

else:
    print("Guardrail status: PASSED")
    print(ai_response)

print("\nPaid API calls: 0")


import json
from pathlib import Path

SOURCE_URL = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

raw_text = Path("schemes_raw.txt").read_text(
    encoding="utf-8"
)

department = "Agriculture - Farmers Welfare Department"

scheme_names = [
    "Training to Farmers",
    "Production of Foundation and Certified Seeds",
    "Distribution of Nuclear Poly Hedrosis Virus",
    "Distribution of Rhizobium Packets - Oilseeds",
    "Distribution of Gypsum"
]

schemes = []

for index, name in enumerate(scheme_names, start=1):

    if name in raw_text:
        schemes.append({
            "scheme_id": f"TN-{index:03d}",
            "name": name,
            "listed_under": department,
            "source_url": SOURCE_URL
        })

with open("schemes.json", "w", encoding="utf-8") as file:
    json.dump(
        schemes,
        file,
        indent=4,
        ensure_ascii=False
    )

print("Data preparation completed.")
print("Total schemes:", len(schemes))
print("Saved to schemes.json")

for scheme in schemes:
    print(scheme["scheme_id"], "-", scheme["name"])

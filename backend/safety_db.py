RECALL_RECORDS = [
    {
        "device_name": "C-Flex Double Pigtail Ureteral Stent",
        "manufacturer": "Cook Inc.",
        "recall_date": "2021-05-02",
        "reason": "Incorrect material causing the stent to be stiffer (increased stiffness) and susceptible to degradation/breakage."
    },
    {
        "device_name": "Contour VL Ureteral Stent Set",
        "manufacturer": "Boston Scientific Corporation",
        "recall_date": "2020-12-30",
        "reason": "Trace amounts of metallic debris (nickel particles) found on the stent from the manufacturing process."
    },
    {
        "device_name": "Universa Soft Ureteral Stent Sets",
        "manufacturer": "Cook Inc.",
        "recall_date": "2020-09-15",
        "reason": "Incorrectly placed in outer boxes labeled as Universa Firm Ureteral Stent Sets."
    }
]

def query_recalls_by_device(device_name: str) -> list:
    results = []
    for r in RECALL_RECORDS:
        if device_name.lower() in r["device_name"].lower() or r["device_name"].lower() in device_name.lower():
            results.append(r)
    return results

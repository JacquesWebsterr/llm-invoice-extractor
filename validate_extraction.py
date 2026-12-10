import json


def validate_record(raw_json: str) -> dict:
    data = json.loads(raw_json)
    items = data.get("items", [])
    calculated_total = round(sum(item["qty"] * item["unit_price"] for item in items), 2)
    reported_total = round(float(data.get("total_amount", 0)), 2)

    data["calculated_total"] = calculated_total
    data["is_valid"] = abs(calculated_total - reported_total) < 0.01
    return data


if __name__ == "__main__":
    sample = '{"items": [{"qty": 4, "unit_price": 12.5}, {"qty": 2, "unit_price": 10.0}], "total_amount": 70.0}'
    print(validate_record(sample))

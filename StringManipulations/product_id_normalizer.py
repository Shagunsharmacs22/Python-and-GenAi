def normalize_product_id(product_id):
    normalized = product_id.upper().replace("_", "-")

    if "-" in normalized:
        prefix, suffix = normalized.split("-", 1)
        return f"{prefix}-{suffix.zfill(3)}"

    return normalized


product_ids = ["prod-001", "PROD_002", "prod-003"]
normalized_ids = []

for product_id in product_ids:
    normalized_ids.append(normalize_product_id(product_id))

print(normalized_ids)

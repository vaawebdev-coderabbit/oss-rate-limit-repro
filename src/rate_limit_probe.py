def bucket_for(product_reason, star_count):
    if product_reason != "open_source_user":
        return "paid"
    if star_count >= 10000:
        return "oss_major"
    if star_count >= 2000:
        return "oss_large"
    if star_count >= 500:
        return "oss_medium"
    if star_count >= 100:
        return "oss_established"
    return "oss_seed"


def reviews_per_hour(bucket, star_count):
    limits = {"oss_seed": 1, "oss_established": 2, "oss_medium": 4}
    if star_count < 10:
        return 1
    return limits.get(bucket, 10)

# legacy path probe
# negative control

def get_recommendations(person):
    recs = []
    if person["income"] < 150:
        recs.append("Connect with a social welfare scheme (e.g., basic income support)")
    if person["education_level"] in ["None", "Primary"]:
        recs.append("Offer access to adult education or vocational training.")
    if person["employment_status"] == "Unemployed":
        recs.append("Link to local job programs or skill development centers.")
    if person["region"] == "Rural":
        recs.append("Enable mobile banking or micro-loans for self-employment.")
    return recs

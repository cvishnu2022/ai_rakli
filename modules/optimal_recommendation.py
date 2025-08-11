import random

def get_random_recommendations_with_constraints(rows):
    recs = []
    for row in rows:
        # Pick random credit limit from constraints
        constraints = [c.strip() for c in row["Credit Limit Constraints"].split(",") if c.strip()]
        possible_limits = [c for c in constraints if c.lower() != "none"]
        if possible_limits:
            credit_limit = random.choice(possible_limits)
        else:
            credit_limit = None

        # Pick random num_customers <= Max Number of Customers
        try:
            max_customers = int(row["Max Number of Customers"])
        except:
            max_customers = 0
        num_customers = random.randint(0, max_customers) if max_customers > 0 else 0

        recs.append({
            "Action": row["Action"],
            "Segment": row["Segment"],
            "Recommended Credit Limit": credit_limit,
            "Recommended Number of Customers": num_customers
        })

    # Random KPIs
    default_impact = random.uniform(-0.05, 0.05)
    gmv_pen = random.uniform(0.4, 0.8)
    return recs, default_impact, gmv_pen

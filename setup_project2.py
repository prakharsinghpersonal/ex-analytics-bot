import pandas as pd
import numpy as np

print("Generating mock employee_surveys.csv...")

# Create a mock dataset
data = {
    'employee_id': np.arange(1, 101),
    'team': np.random.choice(['Engineering', 'Sales', 'Marketing', 'PeopleOps'], 100),
    'manager_rating': np.random.randint(1, 6, 100),
    'work_life_balance_rating': np.random.randint(1, 6, 100),
    'comment': [
        "Love the new projects, but the deadlines are too tight.",
        "My manager is very supportive and provides clear goals.",
        "Compensation seems low compared to the market.",
        "Great team culture, everyone is helpful.",
        "WFH policy is fantastic!",
        "Struggling with burnout, too many meetings.",
        "The sales targets are unrealistic this quarter.",
        "Marketing needs better tools to work effectively.",
        "Career growth opportunities are unclear.",
        "Onboarding was smooth and I felt welcome.",
        "We need more transparency from leadership.",
        "I feel valued and recognized for my work.",
        "The engineering team needs more resources.",
        "Sales commission structure is motivating.",
        "Not enough collaboration between Sales and Marketing.",
        "The new benefits package is a great improvement.",
        "Too much administrative overhead in PeopleOps.",
        "I'm learning a lot in my role.",
        "Need better hardware, my laptop is slow.",
        "Team events are fun and well-organized."
    ] * 5  # Repeat the comments to fill 100 rows
}

df = pd.DataFrame(data)
df.to_csv('employee_surveys.csv', index=False)

print("employee_surveys.csv created successfully with 100 entries.")

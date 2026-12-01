# Writes data/customer_comments.csv: short, made-up notes from customers who called to cancel.
# run from the repo root:  python src/make_customer_comments.py
import random

import pandas as pd

random.seed(314)

comments = [
    "Verizon offered me the same plan for $20 less a month. Hard to say no to that.",
    "I was on hold for over an hour twice this month. Nobody could fix my billing error.",
    "We're moving to Portugal in March, so we won't need the service anymore.",
    "Your prices went up again in January. Third increase in two years.",
    "Honestly the coverage at my new apartment is terrible. Calls drop all the time.",
    "Nothing wrong with you guys, my company now pays for my phone through T-Mobile.",
    "The technician never showed up and I took a day off work for it.",
    "I just don't use the landline anymore. Paying for it makes no sense.",
    "Friend switched to Mint Mobile and pays half what I pay. I'm doing the same.",
    "The app is great and support was friendly, but money is tight right now.",
    "I was charged a fee I never agreed to and it took three calls to get a refund.",
    "My mom passed away and this was her account. Please close it.",
]
random.shuffle(comments)

df = pd.DataFrame({"customer_id": [f"C{1000 + i}" for i in range(len(comments))], "comment": comments})
df.to_csv("data/customer_comments.csv", index=False)
print(df)

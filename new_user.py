from tabulate import tabulate


class NewUser:

    data = {
    "Shandy": ["Basic Plan", 12, "shandy-2134"],
    "Cahya": ["Standard Plan", 24, "cahya-abcd"],
    "Ana": ["Premium Plan", 5, "ana-2f9g"],
    "Bagus": ["Basic Plan", 11, "bagus-9f92"]
    }

    referral_code_database = [value[2] for value in data.values()]

    plan_price = {
        "Basic Plan": 120_000,
        "Standard Plan": 160_000,
        "Premium Plan": 200_000
    }
    
    def __init__(self, username):
        self.username = username
    
    def pick_plan(self, new_plan, code_referral):
        if code_referral in self.referral_code_database:
            price = self.plan_price[new_plan] - (0.04*self.plan_price[new_plan])
        else:
            price = self.plan_price[new_plan]
        
        return price

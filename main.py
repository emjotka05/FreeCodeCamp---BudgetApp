class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount' : amount, 'description' : description})

    def withdraw(self, amount, description=''):
        if(not self.check_funds(amount)):
            return False
        else:
            self.ledger.append({'amount' : -amount, 'description' : description})
            return True

    def get_balance(self):
        balance = 0
        for action in self.ledger:
            balance += action.get('amount')
        return balance

    def transfer(self, amount, anotherCategory):
        if(self.withdraw(amount, f'Transfer to {anotherCategory.name}')):
            anotherCategory.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False
        
    def check_funds(self, amount):
        return False if amount > self.get_balance() else True
    
    def __str__(self):
        namePrint = self.name.center(30, '*') + '\n'
        ledgerPrint = ''
        for action in self.ledger:
            desc = action['description']
            money = action['amount']
            ledgerPrint += f'{desc[:23]:<23}{money:>7.2f}\n'
        balancePrint = f'Total: {self.get_balance()}'
        return namePrint + ledgerPrint + balancePrint


def create_spend_chart(categories):
    widthdrawals_sum = []
    for category in categories:
        w_sum = 0
        for widthdrawal in category.ledger:
            widthrawal_amount = widthdrawal.get('amount')
            if widthrawal_amount < 0:
                w_sum += widthrawal_amount
        widthdrawals_sum.append(-w_sum)
        
    spent_total = sum(widthdrawals_sum)
    
    widthdrawal_percentages = list(map(lambda w: int((w*100)/spent_total)//10*10, widthdrawals_sum))
    
    chart = "Percentage spent by category\n"
    
    for i in range(100, -1, -10):
        chart += f"{i:>3}| "
        for percent in widthdrawal_percentages:
            if percent >= i:
                chart += "o  "
            else:
                chart += "   "
        chart += "\n"
        
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    max_len = max([len(category.name) for category in categories])
    for i in range(max_len):
        chart += "     "
        for category in categories:
            if i < len(category.name):
                chart += f"{category.name[i]}  "
            else:
                chart += "   "
        
        if i < max_len - 1:
            chart += "\n"
            
    return chart
# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run
n = int(input("enter the numbe of transactions: "))

transactions = []


for i in range(n):
    t = int(input("enter transaction amount:"))
    transactions.append(t)
    
categorized = {
    "normal": [],
    "large": [],
    "high_risk": [],
    "invalid": []
} 

for t in transactions:
    if t <= 0:
        categorized["invalid"].append(t)
    elif t <= 500:
        categorized["normal"].append(t)
    elif t <= 2000:
        categorized["large"].append(t)
    else:
        categorized["high_risk"].append(t)
valid_transactions = [t for t in transactions if t > 0]  

total_value = 0
for t in valid_transactions:
    total_value += t
transaction_count = len(transactions)   
high_risk_count = len(categorized["high_risk"])
frequent_flag = False
if transaction_count > 5:
    frequent_flag = True

large_spending_flag = False
if total_value > 5000:
    large_spending_flag = True

suspicious_flag = False
if high_risk_count >= 3:
    suspicious_flag = True


if suspicious_flag:
    final_risk = "High Risk"
elif frequent_flag or large_spending_flag:
    final_risk = "Moderate Risk"
else:
    final_risk = "Low Risk"


summary = (total_value, transaction_count, final_risk)


print("\n--- Transaction Report ---")
print("Categorized Transactions:", categorized)
print("Total Transaction Value:", total_value)
print("Number of Transactions:", transaction_count)
print("Final Risk Classification:", final_risk)
print("Summary Tuple:", summary)
        
        
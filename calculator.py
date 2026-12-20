print(
    "Earned amount:\n"
    "Bubblegum: $202\n"
    "Toffee: $118\n"
    "Ice cream: $2250\n"
    "Milk chocolate: $1680\n"
    "Doughnut: $1075\n"
    "Pancake: $80\n\n"
    f"Income: ${202 + 118 + 2250 + 1680 + 1075 + 80}"
)

staff_expense = int(input("Staff expenses: "))
other_expense = int(input("Other expenses: "))

print(f"Net income: ${(202 + 118 + 2250 + 1680 + 1075 + 80) - staff_expense - other_expense}")

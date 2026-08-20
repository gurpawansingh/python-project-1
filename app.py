from flask import Flask, render_template, request

app = Flask(__name__)

# Store all expenses
expenses = []


# Dashboard / Home Page
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("name")
        amount = request.form.get("amount")

        if name and amount:

            expenses.append({
                "name": name,
                "amount": float(amount)
            })

    # Calculate total expenses
    total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )


# All Expenses Page
@app.route("/expenses")
def show_expenses():

    total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "expenses.html",
        expenses=expenses,
        total=total
    )


# Add Expense Page
@app.route("/add-expense", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":

        name = request.form.get("name")
        amount = request.form.get("amount")

        if name and amount:

            expenses.append({
                "name": name,
                "amount": float(amount)
            })

    total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "add_expense.html",
        expenses=expenses,
        total=total
    )


# About Page
@app.route("/about")
def about():

    return render_template("about.html")


# Run the Flask application
if __name__ == "__main__":
    app.run(debug=True) 
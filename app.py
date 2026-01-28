from flask import Flask, render_template, request, redirect

app = Flask(__name__)

expenses = []
incomes = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        form_type = request.form.get("form_type")

        if form_type == "income":
            amount = request.form["income_amount"]
            source = request.form["source"]
            date = request.form["income_date"]

            income = {
                "amount": amount,
                "source": source,
                "date": date
            }
            incomes.append(income)

        elif form_type == "expense":
            amount = request.form["expense_amount"]
            category = request.form["category"]
            description = request.form["description"]
            date = request.form["expense_date"]

            expense = {
                "amount": amount,
                "category": category,
                "description": description,
                "date": date
            }
            expenses.append(expense)

        return redirect("/")

    total_income = sum(float(inc["amount"]) for inc in incomes)
    total_expense = sum(float(exp["amount"]) for exp in expenses)
    balance = total_income - total_expense

    return render_template(
        "index.html",
        expenses=expenses,
        incomes=incomes,
        total_income=total_income,
        total_expense=total_expense,
        balance=balance
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)

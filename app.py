from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

sales = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        product = request.form["product"]
        quantity = int(request.form["quantity"])
        price = float(request.form["price"])
        total = quantity * price

        sales.append({
            "product": product,
            "quantity": quantity,
            "price": price,
            "total": total
        })
        return redirect(url_for("index"))

    return render_template("index.html", sales=sales)

if __name__ == "__main__":
    app.run(debug=True)

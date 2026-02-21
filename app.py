from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    gpa = None
    
    if request.method == "POST":
        CHEM = float(request.form["CHEM"])
        OOP = float(request.form["OOP"])
        DM = float(request.form["DM"])
        CHF = float(request.form["CHF"])
        PC = float(request.form["PC"])
        CAL = float(request.form["CAL"])
        EDA = float(request.form["EDA"])

        UCHEM = 4
        UOOP = 2
        UDM = 3
        UCHF = 2
        UPC = 3
        UCAL = 3
        UEDA = 3

        total_grades = (
            CHEM * UCHEM +
            OOP * UOOP +
            DM * UDM +
            CHF * UCHF +
            PC * UPC +
            CAL * UCAL +
            EDA * UEDA
        )

        total_units = UCHEM + UOOP + UDM + UCHF + UPC + UCAL + UEDA
        gpa = round(total_grades / total_units, 2)

    return render_template("index.html", gpa=gpa)

if __name__ == "__main__":
    app.run(debug=True)
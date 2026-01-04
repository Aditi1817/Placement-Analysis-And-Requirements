from flask import Flask, render_template, request, redirect, url_for, flash
import pandas as pd
import os

app = Flask(__name__)
app.secret_key = "your_secret_key"
EXCEL_FILE = "users.xlsx"

# Initialize Excel if not exists
if not os.path.exists(EXCEL_FILE):
    df = pd.DataFrame(columns=["Email", "Password", "Feedback"])
    df.to_excel(EXCEL_FILE, index=False)
@app.route('/')
def index():
    return redirect('/signup')

# ---------------- Signup ----------------
@app.route("/signup", methods=["GET","POST"])
def signup():
    if request.method=="POST":
        email = request.form["email"]
        password = request.form["password"]
        df = pd.read_excel(EXCEL_FILE)
        if email in df["Email"].values:
            flash("Email already exists!", "error")
            return redirect(url_for("signup"))
        df = df.append({"Email": email, "Password": password}, ignore_index=True)
        df.to_excel(EXCEL_FILE, index=False)
        flash("Signup successful! Please login.", "success")
        return redirect(url_for("login"))
    return render_template("signup.html")

# ---------------- Login ----------------
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        email = request.form["email"]
        password = request.form["password"]
        df = pd.read_excel(EXCEL_FILE)
        user = df[(df["Email"]==email) & (df["Password"]==password)]
        if not user.empty:
            return redirect(url_for("home"))
        else:
            flash("Invalid email or password!", "error")
            return redirect(url_for("login"))
    return render_template("login.html")

# ---------------- Home ----------------
@app.route("/home")
def home():
    return render_template("home.html")

# ---------------- Dashboard ----------------
@app.route("/dashboard")
def dashboard():
    df = pd.read_excel(EXCEL_FILE)
    return render_template("dashboard.html", users=df.to_dict(orient="records"))

# Dashboard sub-pages
@app.route("/apptitude")
def aptitude():
    return render_template("apptitude.html")

@app.route("/GD")
def gd():
    return render_template("GD.html")

@app.route("/technical_interview")
def technical_interview():
    return render_template("teqchnical.html")

@app.route("/HR_interview")
def hr_interview():
    return render_template("HR.html")

@app.route("/Resume")
def resume():
    return render_template("Resume.html")

# ---------------- Feedback ----------------
@app.route("/feedback", methods=["GET","POST"])
def feedback():
    if request.method=="POST":
        email = request.form["email"]
        feedback_text = request.form["feedback"]
        df = pd.read_excel(EXCEL_FILE)
        df.loc[df["Email"]==email, "Feedback"] = feedback_text
        df.to_excel(EXCEL_FILE, index=False)
        flash("Feedback submitted successfully!", "success")
        return redirect(url_for("home"))
    return render_template("feedback.html")

# ---------------- Other Main Pages ----------------
@app.route("/placement")
def placement():
    return render_template("placement.html")

@app.route("/internship")
def internship():
    return render_template("internship.html")

@app.route("/branch")
def branches():
    return render_template("branch.html")

@app.route("/alumni")
def alumni():
    return render_template("alumini.html")

@app.route("/tpo")
def tpo():
    return render_template("tpo.html")

# Branch sub-pages
@app.route("/CSE")
def cse_branches():
    return render_template("CSE.html")



# ---------------- Run Flask ----------------
if __name__ == "__main__":
    app.run(debug=True)

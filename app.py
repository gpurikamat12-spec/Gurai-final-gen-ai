from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

# Image Generator
@app.route("/image", methods=["GET", "POST"])
def image():
    image = None

    if request.method == "POST":
        style = request.form["style"]

        images = {
            "Ghibli": "https://placehold.co/600x400?text=Ghibli+Style",
            "Disney": "https://placehold.co/600x400?text=Disney+Style",
            "Greyscale": "https://placehold.co/600x400?text=Greyscale"
        }

        image = images[style]

    return render_template("image.html", image=image)

# Poem Generator
@app.route("/poem", methods=["GET","POST"])
def poem():

    poems = {
        "Happy":"Smile every day,\nJoy will always find its way.",
        "Sad":"After every rainy night,\nComes a beautiful morning light.",
        "Love":"Love grows in every heart,\nKeeping every soul apart yet together.",
        "Motivation":"Believe in yourself,\nSuccess is waiting ahead."
    }

    result = ""

    if request.method=="POST":
        emotion = request.form["emotion"]
        result = poems[emotion]

    return render_template("poem.html", poem=result)

# Workout Planner
@app.route("/workout", methods=["GET","POST"])
def workout():

    output = ""

    if request.method=="POST":

        weight = float(request.form["weight"])
        height = float(request.form["height"])

        bmi = weight/((height/100)**2)

        if bmi < 18.5:
            output = f"BMI: {bmi:.1f}<br>Underweight<br>Plan: Strength training + High protein diet"

        elif bmi < 25:
            output = f"BMI: {bmi:.1f}<br>Normal Weight<br>Plan: Cardio + Strength 5 days/week"

        else:
            output = f"BMI: {bmi:.1f}<br>Overweight<br>Plan: Walking + Cardio + Healthy diet"

    return render_template("workout.html", result=output)

if __name__ == "__main__":
    app.run(debug=True)

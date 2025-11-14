from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
guestbook = []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == "POST":
        fname = request.form.get("fname", "").strip()
        lname = request.form.get("lname", "").strip()
        message = request.form.get("message", "").strip()

        if fname and lname and message:
            guestbook.append({"name": f"{fname} {lname}", "message": message})

            print("Current Guestbook:", guestbook)
        return redirect(url_for('index'))


    return render_template('index.html', guestbook=guestbook)

if __name__ == "__main__":
    app.run(debug=True)

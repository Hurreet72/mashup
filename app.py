from flask import Flask, render_template, request, send_file
import os
import zipfile
import subprocess

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        singer = request.form["singer"]
        num = request.form["num"]
        duration = request.form["duration"]
        email = request.form["email"]

        output_name = "result.mp3"

        command = f'python main.py "{singer}" {num} {duration} {output_name}'
        os.system(command)

        zip_path = "output/mashup.zip"

        with zipfile.ZipFile(zip_path, 'w') as zipf:
            zipf.write("output/" + output_name, output_name)

        return send_file(zip_path, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
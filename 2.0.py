from flask import Flask, request, render_template

from textblob import TextBlob

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def emotion():

    if request.method == "POST":

        text = request.form["text"]

        blob = TextBlob(text)

        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        if polarity > 0:
            emotion = "positive sentence"
        elif polarity <0:
            emotion = "negative sentence"
        else:
           emotion = "neutral"
     
        if subjectivity > 0:
           text = "opinion of someone"
        else:
           text = "fact"   
        return render_template(
    "index_2.html",
    emotion=emotion,
    text=text
)                    

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="127.0.0.1",port=5000,debug=True)
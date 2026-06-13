# This is our backend file (also called an API)
#route called members which returns a json array of members

from flask import Flask

app = Flask(__name__)

# Members API Route 

@app.route("/members")

def members():

    return {"members": ["Member 1" , "Member 2", "Member 3"]}

#we need a way to run the app

if __name__ == "__main__":
    app.run(debug=True)


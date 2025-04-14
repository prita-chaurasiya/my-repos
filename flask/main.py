###integrate Html with flask
##http erb  GET and POST
from flask import Flask,redirect,url_for,render_template

app=Flask(__name__)
@app.route('/')
def welcome():
     return render_template('index.html')
if __name__=='__main__':
    app.run(debug=True)
#@app.route('/members')
#def members():
 #   return "welcome to website"


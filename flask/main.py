###integrate Html with flask
##http erb  GET and POST
from flask import Flask,redirect,url_for,render_template

app=Flask(__name__)
@app.route('/')
def welcome():
     return render_template('index.html')

@app.route('/success/<int:score>')
def success(score):
    return "this Person has passed and the marks is "+str(score)

@app.route('/fail/<int:score>')
def fail(score):
     return "the Person has failed and the marks is "+ str(score)
####result check
@app.route('/results/<int:marks>')
def results(marks):
    result=""
    if marks<50:
        result='fail'
    else:
        result='pass'
    return result
    
    return redirect(url_for(result,score=marks))
##result checker html page
@app.route('/submit',methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':


 if __name__=='__main__':
    app.run(debug=True)
#@app.route('/members')
#def members():
 #   return "welcome to website"


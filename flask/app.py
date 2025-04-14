from flask import Flask
##WSGI(web server gateway integrate)
app=Flask(__name__)

@app.route('/')
def welcome():
    return"welcome to priya website"

#@app.route('/members')
#def members():
 #   return "welcome to website"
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

if __name__=='__main__':
    app.run(debug=True)
import sys
sys.path.insert(0,'db/')
from flask import Flask,render_template,request,redirect,url_for
from dbhelper import *

upload_folder ="static/img"
app:any = Flask(__name__)
app.config['UPLOAD_FOLDER'] = upload_folder
@app.route("/register")
def register()->None:
    return render_template('register.html')

@app.route("/save", methods=['POST', 'GET'])
def save() -> None:
    file: any = request.files['webcam']
    idno: str = request.args.get('idno')
    lastname: str = request.args.get('lastname')
    firstname: str = request.args.get('firstname')
    course: str = request.args.get('course')
    level: str = request.args.get('level')
    filename: str = upload_folder + "/" + idno + ".png"
    file.save(filename)
    ok:bool = addrecord('students',idno=idno,lastname=lastname,firstname=firstname,level=level,course=course,image=filename)
    return redirect(url_for('main'))

@app.route("/main")
def main()->None:
    students:list = getall('students')
    return render_template('main.html',students=students)
   
    
if __name__=="__main__":
    app.run(debug=True)
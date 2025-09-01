from flask import Flask,request,render_template,app,url_for,redirect,jsonify
from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,PasswordField
from wtforms.validators import DataRequired,Length,Email


app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'

'''
@app.route('/')
def hello():
    return "<h1>Hello World!</h1>"

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/<name>')
def welcome(name):
    return render_template('welcome.html',name=name)

@app.route('/users',methods=['GET','POST'])
def users():
    usrs={'moaz':'moaz@gmail.com', 'ahmed':'ahmed@gmail.com','mohammed':'mohammed@gmail.com'}
    if request.method == 'GET':
        return  render_template('users.html',users=usrs)
    elif request.method == 'POST':
        return "<h1>this is method post</h1>" 
    

@app.route('/hello')
def wel():
    name= 'Moaz'
    s='welcome to my webpage'
    return render_template('wel.html',name=name,message=s)

class registrationForm(FlaskForm):
    username=StringField('userName: ',validators=[DataRequired(),Length(min=4,max=20)])
    email=StringField('Email: ',validators=[DataRequired(),Email()])
    password=PasswordField('Password: ',validators=[DataRequired(),Length(min=6,max=20)])
    submit=SubmitField('Register')

@app.route('/')
def home():
    return "<h1>Welcome to the Home Page</h1>"

@app.route('/register',methods=['GET','POST'])
def register():
    form = registrationForm()
    if form.validate_on_submit():
        return redirect(url_for('home'))
    return render_template('register.html',form=form)
'''

from flask_sqlalchemy import SQLAlchemy
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
from flask_migrate import Migrate

db = SQLAlchemy(app)
migrate=Migrate(app,db)

class Job(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(50),nullable=False)
    company=db.Column(db.String(50),nullable=False)
    location=db.Column(db.String(50),nullable=False)

    def __repr__(self):
        return f"Job('{self.title}','{self.company}','{self.location}')"
    
@app.route('/')
def home():
    return render_template('base.html')

@app.route('/jobs')
def jobs():
    job_list= Job.query.all()
    return render_template('jobs.html',jobs=job_list)

@app.route('/job/create',methods=['GET','POST'])
def create():
    if request.method=='POST':
        title=request.form['title']
        company=request.form['company']
        location=request.form['location']
        if not title or not company or not location:
            return "All fields are reqired!", 400
        job=Job(title=title,company=company,location=location)
        db.session.add(job)
        db.session.commit()
        return redirect(url_for('create'))
    return render_template('create.html')

@app.route('/api/jobs',methods=['GET'])
def get_jobs():
    jobs=Job.query.all()
    data=[]
    for job in jobs:
        _job={
            'id': job.id,
            'title': job.title,
            'company': job.company,
            'location': job.location
        }
        data.append(_job)
    return jsonify(data)

@app.route('/api/job/<id>',methods=['GET'])
def get_job(id):
    job=Job.query.get_or_404(id)
    data={
        'id': job.id,
        'title': job.title,
        'company': job.company,
        'location': job.location
    }

    return jsonify(data)

@app.route('/api/job/<id>',methods=['PUT'])
def update_job(id):
    job=Job.query.get_or_404(id)
    if request.method=='PUT':
        data=request.get_json()
        job.title=data['title']
        job.company=data['company']
        job.location=data['location']
        db.session.commit()
        return jsonify({'message': 'Job updated successfully'}), 200
    
@app.route('/api/job/add',methods=['POST'])
def add_job():
    data=request.get_json()
    new_job=Job(title=data['title'],company=data['company'],location=data['location'])
    db.session.add(new_job)
    db.session.commit()
    return jsonify({'message': 'Job added successfully'}), 201

@app.route('/api/job/<id>',methods=['DELETE'])
def delete_job(id):
    job=Job.query.get_or_404(id)
    db.session.delete(job)
    db.session.commit()
    return jsonify({'message': 'Job deleted successfully'}), 200
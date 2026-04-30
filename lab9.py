from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask('Developer Portfolio', static_folder='static_lab9', template_folder='templates_lab9')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///projects.db'

db = SQLAlchemy(app)


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    link = db.Column(db.String(300), nullable=False)


@app.route('/')
def main():
    projects = Project.query.all()
    return render_template('index_lab9.html', my_projects=projects)


@app.route('/add', methods=['POST'])
def add_project():
    data = request.json

    new_project = Project(
        title=data['title'],
        link=data['link']
    )

    db.session.add(new_project)
    db.session.commit()

    return 'ok'


@app.route('/delete/<int:project_id>', methods=['DELETE'])
def delete_project(project_id):
    project = Project.query.get(project_id)

    if project:
        db.session.delete(project)
        db.session.commit()

    return 'ok'


@app.route('/clear', methods=['DELETE'])
def clear_projects():
    Project.query.delete()
    db.session.commit()

    return 'ok'


if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)
from flask import Flask, render_template, request

app = Flask(__name__)


class Person:
    def __init__(self, name, email, phone, goal):
        self.name = name
        self.email = email
        self.phone = phone
        self.goal = goal


class Developer(Person):
    def __init__(self, name, email, phone, goal):
        super().__init__(name, email, phone, goal)
        self.skills = []
        self.projects = []
        self.education = []

    def has_value(self, value):
        return bool(value and value.strip())


def parse_lines(value):
    lines = []
    for part in value.replace(",", "\n").splitlines():
        part = part.strip()
        if part:
            lines.append(part)
    return lines


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name', '')
    email = request.form.get('email', '')
    phone = request.form.get('phone', '')
    goal = request.form.get('goal', '')

    developer = Developer(name, email, phone, goal)
    developer.skills = parse_lines(request.form.get('skills', ''))
    developer.projects = parse_lines(request.form.get('projects', ''))
    developer.education = parse_lines(request.form.get('education', ''))

    return render_template('portfolio.html', dev=developer)


if __name__ == '__main__':
    app.run(debug=True)
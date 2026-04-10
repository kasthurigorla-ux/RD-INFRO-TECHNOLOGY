from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple database
students = []

# Home API
@app.route('/')
def home():
    return "Student API is running!"

# GET all students
@app.route('/students', methods=['GET'] )
def get_students():
    return jsonify(students)

# POST - Add student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    students.append(data)
    return jsonify({"message": "Student added", "data": data})

# DELETE student
@app.route('/students/<name>', methods=['DELETE'])
def delete_student(name):
    global students
    students = [s for s in students if s.get("name") != name]
    return jsonify({"message": f"{name} deleted"})

# Run app
if __name__ == '__main__':
    app.run(debug=True)
    

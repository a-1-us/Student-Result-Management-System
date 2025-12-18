import mysql.connector
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS  # Import CORS

app = Flask(__name__, static_folder='Frontend', template_folder='Frontend')  # Set static and template folders

@app.route('/')
def index():
    return render_template('addresult.html')  # Serve HTML file using render_template

@app.route('/addresult.html')
def add_result():
    return render_template('addresult.html')  # Serve addresult.html

CORS(app, resources={r"/*": {"origins": "*"}})

@app.route('/students', methods=['OPTIONS'])
def options_students():
    response = jsonify({'message': 'CORS preflight response'})
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    return response

def get_database_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="78963",
        database="StudentResultDB"
    )

@app.route('/students', methods=['GET'])
def get_students():
    search_id = request.args.get('id', '')
    search_name = request.args.get('name', '')
    print(f"Search ID: {search_id}, Search Name: {search_name}")  # Debugging output
    try:
        conn = get_database_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM Students WHERE 1=1"
        params = []

        if search_id:
            query += " AND StudentID = %s"
            params.append(search_id)
        if search_name:
            query += " AND Name = %s"  # Change to exact match
            params.append(search_name)

        print(f"SQL Query: {query}, Params: {params}")  # Debugging output
        cursor.execute(query, params)
        students = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(students)
    except mysql.connector.Error as err:
        print(f"Error fetching students: {err}")  # Log error
        return jsonify({"error": str(err)}), 500

@app.route('/students', methods=['POST'])
def addresult():
    if request.content_type != 'application/json':
        return jsonify({"error": "Content-Type must be application/json"}), 400

    print("POST /students endpoint hit")  # Debug
    print(f"Headers: {request.headers}")  # Debug headers
    print(f"Content-Type: {request.content_type}")  # Debug content type

    try:
        data = request.json
        print(f"Data received: {data}")  # Debugging log

        # Check if data is None
        if data is None:
            return jsonify({"error": "No data provided"}), 400

        student_id = data['StudentID']  # Updated to match the database schema
        name = data['Name']              # Updated to match the database schema
        roll_no = data['RollNo']         # Updated to match the database schema
        email = data['Email']            # Updated to match the database schema
        department_id = data['DepartmentID']  # Updated to match the database schema
        year_id = data['YearID']         # Updated to match the database schema

        conn = get_database_connection()
        cursor = conn.cursor()
        query = """
            INSERT INTO Students (StudentID, Name, RollNo, Email, DepartmentID, YearID)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (student_id, name, roll_no, email, department_id, year_id))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": f"Student {name} added successfully!"}), 201
    except mysql.connector.Error as err:
        print(f"Error adding student: {err}")  # Log error
        return jsonify({"error": str(err)}), 500

if __name__ == '__main__':
    app.run(port=8000, debug=True)  # Run on port 8000

from flask import Flask, request, jsonify
import pymysql
import os

app = Flask(__name__)

DB_CONFIG = {
    'host': os.environ.get('DB_HOST'),
    'user': os.environ.get('DB_USER', 'admin'),
    'password': os.environ.get('DB_PASSWORD'),
    'db': os.environ.get('DB_NAME', 'feedbackdb'),
    'port': 3306,
    'cursorclass': pymysql.cursors.DictCursor
}

@app.route('/')
def health():
    return jsonify({'status': 'Flask is running'})

@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json(silent=True) or {}

    required = ['name', 'email', 'feedback']
    if not all(data.get(field) for field in required):
        return jsonify({'error': 'Missing required fields'}), 400

    conn = None
    try:
        conn = pymysql.connect(**DB_CONFIG)
        with conn.cursor() as cur:
            cur.execute(
                'INSERT INTO feedback (name, email, feedback) VALUES (%s, %s, %s)',
                (data['name'], data['email'], data['feedback'])
            )
        conn.commit()
        return jsonify({
            'message': 'Feedback submitted successfully!'
        }), 201

    except pymysql.MySQLError:
        app.logger.exception("Database operation failed")
        return jsonify({'error': 'Database operation failed'}), 500

    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

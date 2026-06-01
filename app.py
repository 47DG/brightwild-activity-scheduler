from flask import Flask, render_template, request, jsonify
from datetime import datetime, time, timedelta
import sqlite3
import os

app = Flask(__name__)

# Sample data for serverless environment
SAMPLE_ACTIVITIES = [
    (1, 'Jet Ski Rental', 150.0, 60),
    (2, 'Parasailing', 200.0, 30),
    (3, 'Snorkeling Tour', 80.0, 120),
    (4, 'Sunset Cruise', 250.0, 180),
    (5, 'Fishing Charter', 300.0, 240),
    (6, 'Kayak Rental', 50.0, 120),
    (7, 'Paddle Board', 40.0, 60),
    (8, 'Beach Volleyball', 75.0, 120),
    (9, 'Tennis Court', 60.0, 60),
    (10, 'Pool Games', 50.0, 60),
    (11, 'Spa Massage', 120.0, 60),
    (12, 'Yoga Class', 40.0, 45),
    (13, 'Cooking Class', 150.0, 120),
    (14, 'Wine Tasting', 80.0, 60),
    (15, 'Live Music', 200.0, 120),
    (16, 'Dance Lessons', 60.0, 60),
    (17, 'Art Class', 90.0, 120),
    (18, 'Photography Tour', 180.0, 180),
    (19, 'Historical Tour', 70.0, 120),
    (20, 'Shopping Excursion', 100.0, 240)
]

# In-memory storage for serverless environment
if os.getenv('VERCEL'):
    BOOKINGS_STORAGE = []
else:
    BOOKINGS_STORAGE = None

def get_db_connection():
    """Get database connection - handles both local and serverless"""
    conn = sqlite3.connect(':memory:')
    init_schema(conn)
    return conn

def init_schema(conn):
    """Initialize database schema and sample data"""
    cursor = conn.cursor()
    
    # Create activities table
    cursor.execute('''
        CREATE TABLE activities (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            default_rate REAL NOT NULL,
            default_duration INTEGER NOT NULL
        )
    ''')
    
    # Create bookings table
    cursor.execute('''
        CREATE TABLE bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            guest_name TEXT NOT NULL,
            amount_due REAL NOT NULL,
            FOREIGN KEY (activity_id) REFERENCES activities (id)
        )
    ''')
    
    # Insert sample activities
    cursor.executemany('''
        INSERT INTO activities (id, title, default_rate, default_duration)
        VALUES (?, ?, ?, ?)
    ''', SAMPLE_ACTIVITIES)
    
    # Add sample bookings for demo
    today = datetime.now().strftime('%Y-%m-%d')
    sample_bookings = [
        (1, today, '09:00', '10:00', 'Sarah Johnson', 150.00),
        (3, today, '10:30', '12:30', 'Mike Smith', 160.00),
        (4, today, '14:00', '17:00', 'Emily Davis', 250.00),
        (6, today, '11:00', '13:00', 'John Wilson', 100.00),
    ]
    
    cursor.executemany('''
        INSERT INTO bookings (activity_id, date, start_time, end_time, guest_name, amount_due)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', sample_bookings)
    
    conn.commit()

@app.route('/')
def index():
    """Main scheduling interface"""
    return render_template('index.html')

@app.route('/api/activities')
def get_activities():
    """Get all activities"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM activities ORDER BY title')
    activities = []
    for row in cursor.fetchall():
        activities.append({
            'id': row[0],
            'title': row[1],
            'default_rate': row[2],
            'default_duration': row[3]
        })
    conn.close()
    return jsonify(activities)

@app.route('/api/bookings')
def get_bookings():
    """Get all bookings for a specific date"""
    date = request.args.get('date', datetime.now().strftime('%Y-%m-%d'))
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT b.*, a.title 
        FROM bookings b 
        JOIN activities a ON b.activity_id = a.id 
        WHERE b.date = ?
        ORDER BY b.start_time
    ''', (date,))
    
    bookings = []
    for row in cursor.fetchall():
        bookings.append({
            'id': row[0],
            'activity_id': row[1],
            'date': row[2],
            'start_time': row[3],
            'end_time': row[4],
            'guest_name': row[5],
            'amount_due': row[6],
            'activity_title': row[7]
        })
    
    conn.close()
    return jsonify(bookings)

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Create a new booking"""
    data = request.get_json()
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO bookings (activity_id, date, start_time, end_time, guest_name, amount_due)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            data['activity_id'],
            data['date'], 
            data['start_time'],
            data['end_time'],
            data['guest_name'],
            data['amount_due']
        ))
        
        conn.commit()
        booking_id = cursor.lastrowid
        conn.close()
        
        return jsonify({'success': True, 'booking_id': booking_id})
        
    except Exception as e:
        conn.close()
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/bookings/<int:booking_id>', methods=['DELETE'])
def delete_booking(booking_id):
    """Delete a booking"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM bookings WHERE id = ?', (booking_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'environment': 'vercel' if os.getenv('VERCEL') else 'local'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
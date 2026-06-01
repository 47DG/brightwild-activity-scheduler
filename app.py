from flask import Flask, render_template, request, jsonify
from datetime import datetime, time, timedelta
import sqlite3
import os

app = Flask(__name__)

# Database setup
def init_db():
    """Initialize the database with activities and bookings tables"""
    conn = sqlite3.connect('brightwild_scheduler.db')
    cursor = conn.cursor()
    
    # Create activities table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS activities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            default_rate REAL NOT NULL,
            default_duration INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create bookings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            guest_name TEXT NOT NULL,
            amount_due REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (activity_id) REFERENCES activities (id)
        )
    ''')
    
    # Insert sample activities if table is empty
    cursor.execute('SELECT COUNT(*) FROM activities')
    if cursor.fetchone()[0] == 0:
        activities = [
            ('Jet Ski Rental', 150.0, 60),
            ('Parasailing', 200.0, 30),
            ('Snorkeling Tour', 80.0, 120),
            ('Sunset Cruise', 250.0, 180),
            ('Fishing Charter', 300.0, 240),
            ('Kayak Rental', 50.0, 120),
            ('Paddle Board', 40.0, 60),
            ('Beach Volleyball', 75.0, 120),
            ('Tennis Court', 60.0, 60),
            ('Pool Games', 50.0, 60),
            ('Spa Massage', 120.0, 60),
            ('Yoga Class', 40.0, 45),
            ('Cooking Class', 150.0, 120),
            ('Wine Tasting', 80.0, 60),
            ('Live Music', 200.0, 120),
            ('Dance Lessons', 60.0, 60),
            ('Art Class', 90.0, 120),
            ('Photography Tour', 180.0, 180),
            ('Historical Tour', 70.0, 120),
            ('Shopping Excursion', 100.0, 240)
        ]
        
        cursor.executemany('''
            INSERT INTO activities (title, default_rate, default_duration)
            VALUES (?, ?, ?)
        ''', activities)
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """Main scheduling interface"""
    return render_template('index.html')

@app.route('/api/activities')
def get_activities():
    """Get all activities"""
    conn = sqlite3.connect('brightwild_scheduler.db')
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
    
    conn = sqlite3.connect('brightwild_scheduler.db')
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
            'activity_title': row[8]
        })
    
    conn.close()
    return jsonify(bookings)

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Create a new booking"""
    data = request.get_json()
    
    conn = sqlite3.connect('brightwild_scheduler.db')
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
    conn = sqlite3.connect('brightwild_scheduler.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM bookings WHERE id = ?', (booking_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

# Initialize database on startup
init_db()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
#!/usr/bin/env python3
"""
Demo data script for Brightwild Activity Scheduler
Creates sample bookings for testing the interface
"""

import sqlite3
from datetime import datetime, timedelta

def create_demo_bookings():
    """Create sample bookings for today and tomorrow"""
    conn = sqlite3.connect('brightwild_scheduler.db')
    cursor = conn.cursor()
    
    # Get today and tomorrow's dates
    today = datetime.now().strftime('%Y-%m-%d')
    tomorrow = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
    
    # Sample bookings for today
    today_bookings = [
        (1, today, '09:00', '10:00', 'Sarah Johnson', 150.00),  # Jet Ski
        (3, today, '10:30', '12:30', 'Mike Smith', 160.00),    # Snorkeling Tour
        (4, today, '14:00', '17:00', 'Emily Davis', 250.00),   # Sunset Cruise
        (6, today, '11:00', '13:00', 'John Wilson', 100.00),   # Kayak Rental
        (11, today, '15:30', '16:30', 'Lisa Brown', 120.00),   # Spa Massage
    ]
    
    # Sample bookings for tomorrow
    tomorrow_bookings = [
        (2, tomorrow, '08:00', '08:30', 'Alex Rodriguez', 200.00),  # Parasailing
        (5, tomorrow, '06:00', '10:00', 'David Thompson', 300.00),  # Fishing Charter
        (12, tomorrow, '09:00', '09:45', 'Maria Garcia', 40.00),    # Yoga Class
        (13, tomorrow, '16:00', '18:00', 'Robert Lee', 150.00),     # Cooking Class
        (18, tomorrow, '14:00', '17:00', 'Jennifer White', 180.00), # Photography Tour
    ]
    
    # Insert bookings
    all_bookings = today_bookings + tomorrow_bookings
    
    for booking in all_bookings:
        cursor.execute('''
            INSERT INTO bookings (activity_id, date, start_time, end_time, guest_name, amount_due)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', booking)
    
    conn.commit()
    conn.close()
    
    print(f"✅ Created {len(all_bookings)} demo bookings")
    print(f"📅 Today ({today}): {len(today_bookings)} bookings")
    print(f"📅 Tomorrow ({tomorrow}): {len(tomorrow_bookings)} bookings")
    print("\n🎯 Demo bookings include:")
    print("   • Jet Ski with Sarah Johnson")
    print("   • Snorkeling Tour with Mike Smith")
    print("   • Sunset Cruise with Emily Davis")
    print("   • And more diverse activities...")
    print("\n🚀 Start the scheduler and see them in action!")

if __name__ == '__main__':
    create_demo_bookings()
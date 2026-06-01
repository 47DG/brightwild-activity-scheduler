# 🌊 Brightwild Activity Scheduler

A beautiful, responsive web application for scheduling guest activities at Brightwild properties.

## ✨ Features

- **15-minute time slots** from 6 AM to 10 PM
- **20 pre-loaded activities** with realistic Key West pricing
- **Visual calendar interface** with booking conflict detection
- **Automatic pricing** based on activity rates and duration
- **Mobile-responsive design** for use on any device
- **Real-time updates** and smooth user experience

## 🎯 Activities Included

1. Jet Ski Rental ($150/hr)
2. Parasailing ($200 for 30min)
3. Snorkeling Tour ($80 for 2hrs)
4. Sunset Cruise ($250 for 3hrs)
5. Fishing Charter ($300 for 4hrs)
6. Kayak Rental ($50/hr)
7. Paddle Board ($40/hr)
8. Beach Volleyball ($75 for 2hrs)
9. Tennis Court ($60/hr)
10. Pool Games ($50/hr)
11. Spa Massage ($120/hr)
12. Yoga Class ($40 for 45min)
13. Cooking Class ($150 for 2hrs)
14. Wine Tasting ($80/hr)
15. Live Music ($200 for 2hrs)
16. Dance Lessons ($60/hr)
17. Art Class ($90 for 2hrs)
18. Photography Tour ($180 for 3hrs)
19. Historical Tour ($70 for 2hrs)
20. Shopping Excursion ($100 for 4hrs)

## 🚀 Quick Start

1. **Start the application:**
   ```bash
   ./start.sh
   ```

2. **Open your browser:**
   Navigate to `http://localhost:5000`

3. **Start booking activities:**
   - Click any available time slot
   - Select an activity
   - Enter guest details
   - Automatic amount calculation
   - Submit booking

## 🛠️ Technical Details

- **Backend:** Python Flask
- **Database:** SQLite with activities and bookings tables
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Responsive:** Works on desktop, tablet, and mobile

## 📱 Usage

1. **View Schedule:** See all bookings for the selected date
2. **Add Activity:** Click "Add Activity" or any empty time slot
3. **Select Activity:** Choose from 20 pre-configured options
4. **Set Time:** Pick start/end time with 15-minute precision
5. **Guest Details:** Enter guest name for the booking
6. **Confirm:** Amount auto-calculates based on duration

## 🎨 Design Features

- **Ocean-inspired gradient** background
- **Glass-morphism header** with backdrop blur
- **Color-coded time slots** (available vs booked)
- **Smooth animations** and hover effects
- **Professional typography** and spacing

## 💡 Future Enhancements

- Integration with Brightwild VenusOS
- Email confirmations
- Payment processing
- Staff assignment
- Recurring bookings
- Mobile app

## 📊 Database Schema

### Activities Table
- id (Primary Key)
- title (Text)
- default_rate (Real)
- default_duration (Integer, minutes)
- created_at (Timestamp)

### Bookings Table
- id (Primary Key)
- activity_id (Foreign Key)
- date (Text, YYYY-MM-DD)
- start_time (Text, HH:MM)
- end_time (Text, HH:MM)
- guest_name (Text)
- amount_due (Real)
- created_at (Timestamp)

Built with ❤️ for Brightwild Operations
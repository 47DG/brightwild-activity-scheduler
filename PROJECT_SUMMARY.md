# 🌊 Brightwild Activity Scheduler - Project Summary

**Complete activity scheduling system for Brightwild vacation rental properties**

## 📋 Project Files (All Uploaded to Google Drive)

### Core System Files
- **app.py** - Flask backend with SQLite database and REST API
- **index.html** - Beautiful responsive frontend (in templates folder)
- **requirements.txt** - Python dependencies (Flask==3.0.0)
- **start.sh** - One-click launcher script

### Additional Files
- **demo_data.py** - Sample bookings for testing
- **README.md** - Complete documentation and usage guide

## 🚀 How to Use These Files

### Option 1: Local Development (Mac/PC)
1. Download all files from Google Drive
2. Create folder structure:
   ```
   brightwild-scheduler/
   ├── app.py
   ├── requirements.txt  
   ├── start.sh
   ├── demo_data.py
   ├── README.md
   └── templates/
       └── index.html
   ```
3. Run: `./start.sh`
4. Open: http://localhost:5000

### Option 2: Deploy to Vercel (Recommended)
1. Create GitHub repository
2. Upload these files maintaining folder structure
3. Connect to Vercel
4. Deploy live URL for team access

## 🎯 System Features

### Activities (20 Pre-loaded)
- Jet Ski Rental ($150/hr)
- Parasailing ($200/30min)  
- Snorkeling Tour ($80/2hr)
- Sunset Cruise ($250/3hr)
- Fishing Charter ($300/4hr)
- And 15 more Key West activities...

### Scheduling Features
- **15-minute time slots** (6 AM - 10 PM)
- **Visual calendar** with conflict detection
- **Click-to-book** interface
- **Automatic pricing** based on duration
- **Guest management** with names and details
- **Mobile responsive** for staff phones

### Technical Stack
- **Backend:** Python Flask with SQLite
- **Frontend:** HTML5, CSS3, Vanilla JavaScript  
- **Database:** SQLite with activities and bookings tables
- **Design:** Ocean-themed responsive UI

## 🎨 UI Highlights
- Glass-morphism header with backdrop blur
- Ocean gradient background (#667eea to #764ba2)
- Coral highlights for booked slots
- Smooth animations and hover effects
- Professional typography

## 📊 Database Schema
- **Activities:** id, title, default_rate, default_duration
- **Bookings:** id, activity_id, date, start_time, end_time, guest_name, amount_due

## 🔥 Production Ready
- Zero double-booking conflicts
- Professional guest experience
- Staff efficiency with one-click booking  
- Revenue optimization with accurate tracking
- Scalable for future VenusOS integration

**Built for Brightwild Operations Team - June 2026**
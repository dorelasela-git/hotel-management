# Hotel Management Backend - Python Flask API

This is a Flask-based REST API backend for the Hotel Management system that connects to TiDB Cloud.

## Setup

### 1. Create Virtual Environment
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Database Connection

Edit the `.env` file with your TiDB Cloud credentials:

```env
DB_HOST=gateway01.eu-central-1.prod.aws.tidbcloud.com
DB_PORT=4000
DB_USER=2bco8uub28jpKiFroot
DB_PASSWORD=your_actual_password
DB_NAME=billing_db
DB_SSL_CA=/etc/ssl/cert.pem

FLASK_PORT=5000
FLASK_ENV=development
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
```

### 4. Start the Backend Server
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Health Check
- **GET** `/api/health` - Check if the server and database are connected

### Guests
- **GET** `/api/guests` - Get all guests

### Rooms
- **GET** `/api/rooms` - Get all rooms

### Bookings
- **GET** `/api/bookings` - Get all bookings
- **POST** `/api/bookings` - Create a new booking

## Database Schema Expected

The backend expects the following tables in your TiDB database:

- `guests` - Guest information
- `rooms` - Room details
- `bookings` - Booking records

## Environment Variables

- `DB_HOST` - Database host
- `DB_PORT` - Database port (default: 4000)
- `DB_USER` - Database username
- `DB_PASSWORD` - Database password
- `DB_NAME` - Database name
- `DB_SSL_CA` - SSL certificate path
- `FLASK_PORT` - Flask server port (default: 5000)
- `FLASK_ENV` - Flask environment (development/production)
- `CORS_ORIGINS` - Comma-separated list of allowed origins

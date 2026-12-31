"""
Hotel Management System - API Backend
Integrates billing_db, booking_db, and maintenance_db
"""

import os
import re
import mysql.connector
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
from decimal import Decimal
from werkzeug.security import generate_password_hash, check_password_hash

try:
    from homepage_bac import homepage_bp
except ImportError:
    from api.homepage_bac import homepage_bp

load_dotenv()

app = Flask(__name__)

# Configure CORS
cors_origins = os.getenv('CORS_ORIGINS', 'http://localhost:5173,http://localhost:3000').split(',')
CORS(app, resources={r"/*": {"origins": cors_origins}})
app.register_blueprint(homepage_bp)

# Database configuration
def get_db_config(database_name=None):
    """Get database configuration with timeouts"""
    config = {
        'host': os.getenv('DB_HOST'),
        'port': int(os.getenv('DB_PORT', 4000)),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD'),
        'ssl_disabled': False,
        'connection_timeout': 10,  # 10 second timeout
        'autocommit': True,
    }
    if database_name:
        config['database'] = database_name
    return config

def get_db_connection(database_name=None):
    """Create and return a database connection with timeout"""
    try:
        config = get_db_config(database_name)
        connection = mysql.connector.connect(**config)
        return connection
    except mysql.connector.Error as err:
        print(f"Database connection error: {err}")
        raise

def dict_from_cursor(cursor):
    """Convert cursor results to dictionary"""
    columns = [desc[0] for desc in cursor.description]
    return columns

class DecimalEncoder:
    """Helper to encode Decimal values to float"""
    @staticmethod
    def default(o):
        if isinstance(o, Decimal):
            return float(o)
        raise TypeError(repr(o) + " is not JSON serializable")

# ==================== HEALTH CHECK ====================
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint - verify all databases are accessible"""
    try:
        results = {}
        for db_name in ['billing_db', 'booking_db', 'maintenance_db']:
            try:
                connection = get_db_connection(db_name)
                cursor = connection.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                cursor.close()
                connection.close()
                results[db_name] = 'connected'
            except Exception as e:
                results[db_name] = f'failed: {str(e)}'
        
        all_connected = all(v == 'connected' for v in results.values())
        status = 'healthy' if all_connected else 'unhealthy'
        return jsonify({'status': status, 'databases': results}), 200 if all_connected else 500
    except Exception as e:
        return jsonify({'status': 'unhealthy', 'error': str(e)}), 500

# ==================== BOOKING DATABASE - GUESTS ====================
@app.route('/api/guests', methods=['GET'])
def get_guests():
    """Get all guests"""
    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM guests")
        guests = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(guests), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/guests/<int:guest_id>', methods=['GET'])
def get_guest(guest_id):
    """Get a specific guest"""
    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM guests WHERE id = %s", (guest_id,))
        guest = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if not guest:
            return jsonify({'error': 'Guest not found'}), 404
        return jsonify(guest), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/guests', methods=['POST'])
def create_guest():
    """Create a new guest"""
    try:
        data = request.get_json()
        connection = get_db_connection('booking_db')
        cursor = connection.cursor()
        
        query = """
            INSERT INTO guests (full_name, phone, email, preferred_language, address, tax_number)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.get('full_name'),
            data.get('phone'),
            data.get('email'),
            data.get('preferred_language', 'en'),
            data.get('address'),
            data.get('tax_number')
        ))
        connection.commit()
        guest_id = cursor.lastrowid
        cursor.close()
        connection.close()
        
        return jsonify({'id': guest_id, 'message': 'Guest created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== BOOKING DATABASE - ROOM TYPES ====================
@app.route('/api/room-types', methods=['GET'])
def get_room_types():
    """Get all room types"""
    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM room_types")
        room_types = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(room_types), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== BOOKING DATABASE - RESERVATIONS ====================
@app.route('/api/reservations', methods=['GET'])
def get_reservations():
    """Get all reservations"""
    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT r.*, g.full_name, g.email, rt.name as room_type_name
            FROM reservations r
            JOIN guests g ON r.guest_id = g.id
            JOIN room_types rt ON r.room_type_id = rt.id
        """)
        reservations = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(reservations), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reservations/<int:reservation_id>', methods=['GET'])
def get_reservation(reservation_id):
    """Get a specific reservation"""
    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT r.*, g.full_name, g.email, rt.name as room_type_name
            FROM reservations r
            JOIN guests g ON r.guest_id = g.id
            JOIN room_types rt ON r.room_type_id = rt.id
            WHERE r.id = %s
        """, (reservation_id,))
        reservation = cursor.fetchone()
        cursor.close()
        connection.close()
        
        if not reservation:
            return jsonify({'error': 'Reservation not found'}), 404
        return jsonify(reservation), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reservations', methods=['POST'])
def create_reservation():
    """Create a new reservation"""
    try:
        data = request.get_json()
        connection = get_db_connection('booking_db')
        cursor = connection.cursor()
        
        query = """
            INSERT INTO reservations 
            (reservation_number, guest_id, room_type_id, room_id, check_in, check_out, num_guests, status, total_amount)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(query, (
            data.get('reservation_number'),
            data.get('guest_id'),
            data.get('room_type_id'),
            data.get('room_id'),
            data.get('check_in'),
            data.get('check_out'),
            data.get('num_guests'),
            data.get('status', 'confirmed'),
            data.get('total_amount', 0)
        ))
        connection.commit()
        reservation_id = cursor.lastrowid
        cursor.close()
        connection.close()
        
        return jsonify({'id': reservation_id, 'message': 'Reservation created'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== MAINTENANCE DATABASE - ROOMS ====================
@app.route('/api/rooms', methods=['GET'])
def get_rooms():
    """Get all rooms with their current status"""
    try:
        connection = get_db_connection('maintenance_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT r.*, rt.name as room_type_name
            FROM rooms r
            JOIN room_types rt ON r.room_type_id = rt.id
        """)
        rooms = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(rooms), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rooms/<int:room_id>', methods=['GET'])
def get_room(room_id):
    """Get a specific room with status history"""
    try:
        connection = get_db_connection('maintenance_db')
        cursor = connection.cursor(dictionary=True)
        
        # Get room details
        cursor.execute("""
            SELECT r.*, rt.name as room_type_name
            FROM rooms r
            JOIN room_types rt ON r.room_type_id = rt.id
            WHERE r.id = %s
        """, (room_id,))
        room = cursor.fetchone()
        
        if not room:
            cursor.close()
            connection.close()
            return jsonify({'error': 'Room not found'}), 404
        
        # Get status history
        cursor.execute("""
            SELECT * FROM room_status_history
            WHERE room_id = %s
            ORDER BY changed_at DESC
            LIMIT 10
        """, (room_id,))
        history = cursor.fetchall()
        
        room['status_history'] = history
        cursor.close()
        connection.close()
        
        return jsonify(room), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rooms/<int:room_id>/status', methods=['PUT'])
def update_room_status(room_id):
    """Update room status"""
    try:
        data = request.get_json()
        connection = get_db_connection('maintenance_db')
        cursor = connection.cursor()
        
        # Get current state
        cursor.execute("SELECT state FROM rooms WHERE id = %s", (room_id,))
        result = cursor.fetchone()
        
        if not result:
            cursor.close()
            connection.close()
            return jsonify({'error': 'Room not found'}), 404
        
        from_state = result[0]
        to_state = data.get('state')
        
        # Update room status
        cursor.execute("""
            UPDATE rooms 
            SET state = %s, state_version = state_version + 1, updated_at = NOW()
            WHERE id = %s
        """, (to_state, room_id))
        
        # Record status change
        cursor.execute("""
            INSERT INTO room_status_history 
            (room_id, from_state, to_state, reason_code, reason_text, actor_type, actor_id, changed_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, NOW())
        """, (
            room_id,
            from_state,
            to_state,
            data.get('reason_code', 'MANUAL_UPDATE'),
            data.get('reason_text'),
            data.get('actor_type', 'USER'),
            data.get('actor_id')
        ))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Room status updated'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== BILLING DATABASE - INVOICES ====================
@app.route('/api/invoices', methods=['GET'])
def get_invoices():
    """Get all invoices"""
    try:
        connection = get_db_connection('billing_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM invoices ORDER BY created_at DESC")
        invoices = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(invoices), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/invoices/<invoice_id>', methods=['GET'])
def get_invoice(invoice_id):
    """Get a specific invoice with line items"""
    try:
        connection = get_db_connection('billing_db')
        cursor = connection.cursor(dictionary=True)
        
        # Get invoice
        cursor.execute("SELECT * FROM invoices WHERE id = %s", (invoice_id,))
        invoice = cursor.fetchone()
        
        if not invoice:
            cursor.close()
            connection.close()
            return jsonify({'error': 'Invoice not found'}), 404
        
        # Get invoice lines
        cursor.execute("SELECT * FROM invoice_lines WHERE invoice_id = %s", (invoice_id,))
        lines = cursor.fetchall()
        
        invoice['lines'] = lines
        cursor.close()
        connection.close()
        
        return jsonify(invoice), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== BILLING DATABASE - PAYMENTS ====================
@app.route('/api/payments', methods=['GET'])
def get_payments():
    """Get all payments"""
    try:
        connection = get_db_connection('billing_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM payments ORDER BY created_at DESC")
        payments = cursor.fetchall()
        cursor.close()
        connection.close()
        return jsonify(payments), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/payments', methods=['POST'])
def create_payment():
    """Record a payment"""
    try:
        data = request.get_json()
        connection = get_db_connection('billing_db')
        cursor = connection.cursor()
        
        query = """
            INSERT INTO payments (invoice_id, entry_type, method, amount, paid_on, recorded_by, notes, created_at)
            VALUES (UUID(), %s, %s, %s, %s, %s, %s, NOW())
        """
        cursor.execute(query, (
            data.get('invoice_id'),
            data.get('entry_type', 'PAYMENT'),
            data.get('method'),
            data.get('amount'),
            data.get('paid_on'),
            data.get('recorded_by'),
            data.get('notes')
        ))
        connection.commit()
        cursor.close()
        connection.close()
        
        return jsonify({'message': 'Payment recorded'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== AUTH - USERS (booking_db) ====================
EMAIL_PATTERN = re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]+$')
MIN_PASSWORD_LENGTH = 8

@app.route('/api/auth/register', methods=['POST'])
def register_user():
    """Create a user account; the password is stored only as a salted hash"""
    data = request.get_json(silent=True) or {}
    email = (data.get('email') or '').strip().lower()
    password = data.get('password') or ''

    if not EMAIL_PATTERN.match(email):
        return jsonify({'error': 'Enter a valid email address.'}), 400
    if len(password) < MIN_PASSWORD_LENGTH:
        return jsonify({'error': f'Password must be at least {MIN_PASSWORD_LENGTH} characters.'}), 400

    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO users (email, password_hash) VALUES (%s, %s)",
            (email, generate_password_hash(password)),
        )
        connection.commit()
        cursor.close()
        connection.close()
        return jsonify({'message': 'Account created'}), 201
    except mysql.connector.IntegrityError:
        # Unique key on users.email
        return jsonify({'error': 'An account with this email already exists.'}), 409
    except Exception as e:
        print(f"Register error: {e}")
        return jsonify({'error': 'Could not create account.'}), 500

@app.route('/api/auth/login', methods=['POST'])
def login_user():
    """Check email and password against users.password_hash"""
    data = request.get_json(silent=True) or {}
    email = (data.get('email') or '').strip().lower()
    password = data.get('password') or ''

    invalid = jsonify({'error': 'Invalid email or password.'}), 401
    if not email or not password:
        return invalid

    try:
        connection = get_db_connection('booking_db')
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, email, password_hash, user_role FROM users WHERE email = %s",
            (email,),
        )
        user = cursor.fetchone()
        cursor.close()
        connection.close()

        if not user or not check_password_hash(user['password_hash'], password):
            return invalid

        return jsonify({
            'id': user['id'],
            'email': user['email'],
            'user_role': user['user_role'],
        }), 200
    except Exception as e:
        print(f"Login error: {e}")
        return jsonify({'error': 'Could not log in.'}), 500

# ==================== ERROR HANDLERS ====================
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)

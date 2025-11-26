from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# --- Configuration ---
# Uses Environment Variables set in docker-compose.yml
DB_USER = os.environ.get('POSTGRES_USER')
DB_PASS = os.environ.get('POSTGRES_PASSWORD')
DB_NAME = os.environ.get('POSTGRES_DB')
DB_HOST = 'db' # This uses the service name defined in docker-compose.yml

# SQLAlchemy Database Connection URI
app.config['SQLALCHEMY_DATABASE_URI'] = f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:5432/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Database Model ---
class DataEntry(db.Model):
    __tablename__ = 'data_entries'
    id = db.Column(db.Integer, primary_key=True)
    value = db.Column(db.String(120), unique=False, nullable=False)

    def __repr__(self):
        return f'<DataEntry {self.value}>'

# --- Routes ---

@app.route('/')
def index():
    try:
        # Create tables if they don't exist (only needed on first run)
        db.create_all()
    except Exception as e:
        return f"<h1 style='color: red;'>Database Connection Error!</h1><p>{e}</p>"

    # Add a new entry every time the page is loaded
    new_entry = DataEntry(value=f"Log entry: {DataEntry.query.count() + 1}")
    db.session.add(new_entry)
    db.session.commit()

    # Query and display the count
    count = DataEntry.query.count()
    
    return f"""
    <div style='font-family: sans-serif; text-align: center; padding: 20px; background-color: #f4f7f6;'>
        <h1 style='color: #2c3e50;'>Two-Tier Docker App Running!</h1>
        <p style='font-size: 1.2em;'>Connected successfully to the PostgreSQL database.</p>
        <div style='border: 2px solid #3498db; padding: 15px; display: inline-block; background-color: white; border-radius: 8px;'>
            <h2 style='color: #2980b9;'>Total Entries in Database:</h2>
            <p style='font-size: 3em; font-weight: bold; color: #e74c3c;'>{count}</p>
        </div>
        <p>Refresh the page to see the count increase!</p>
    </div>
    """

if __name__ == '__main__':
    # When running inside Docker, host='0.0.0.0' is necessary to be publicly accessible
    app.run(host='0.0.0.0', port=5000)

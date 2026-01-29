from flask import Flask, render_template, request, jsonify
from models import db, Incident
from datetime import datetime
import os

app = Flask(__name__)

# Database Configuration
# You might need to change the DB_URI based on your local PostgreSQL setup
# Default: postgresql://username:password@localhost/database_name
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASS = os.getenv('DB_PASS', 'postgres')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_NAME = os.getenv('DB_NAME', 'incident_db')

app.config['SQLALCHEMY_DATABASE_URI'] = f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/incidents', methods=['GET'])
def get_incidents():
    incidents = Incident.query.order_by(Incident.created_at.desc()).all()
    return jsonify([i.to_dict() for i in incidents])

@app.route('/api/incidents', methods=['POST'])
def create_incident():
    data = request.json
    new_incident = Incident(
        number=data['number'],
        short_description=data['short_description'],
        priority=data['priority'],
        status='New'
    )
    db.session.add(new_incident)
    db.session.commit()
    return jsonify(new_incident.to_dict()), 201

@app.route('/api/incidents/<sys_id>', methods=['PUT'])
def update_incident(sys_id):
    incident = Incident.query.get_or_404(sys_id)
    data = request.json
    
    if 'status' in data:
        incident.status = data['status']
    if 'short_description' in data:
        incident.short_description = data['short_description']
    if 'priority' in data:
        incident.priority = data['priority']
        
    db.session.commit()
    return jsonify(incident.to_dict())

@app.route('/api/incidents/<sys_id>/escalate', methods=['POST'])
def escalate_incident(sys_id):
    incident = Incident.query.get_or_404(sys_id)
    
    # State Machine Logic
    if incident.escalation_level < 3:
        incident.escalation_level += 1
        incident.escalation_time = datetime.utcnow()
        db.session.commit()
        return jsonify(incident.to_dict())
    else:
        return jsonify({'error': 'Incident is already at the maximum escalation level'}), 400

@app.route('/api/incidents/<sys_id>', methods=['DELETE'])
def delete_incident(sys_id):
    incident = Incident.query.get_or_404(sys_id)
    db.session.delete(incident)
    db.session.commit()
    return '', 204

if __name__ == '__main__':
    with app.app_context():
        # Create tables if they don't exist
        db.create_all()
    app.run(debug=True, port=5000)

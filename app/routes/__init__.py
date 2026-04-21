from flask import Blueprint, request, jsonify
from app import db
from app.models import UserInput
from datetime import datetime
import re

api_bp = Blueprint('api', __name__)

@api_bp.route('/inputs', methods=['GET'])
def list_inputs():
    inputs = UserInput.query.order_by(UserInput.created_at.desc()).all()
    return jsonify([inp.to_dict() for inp in inputs])

@api_bp.route('/inputs/<int:id>', methods=['GET'])
def get_input(id):
    inp = UserInput.query.get_or_404(id)
    return jsonify(inp.to_dict())

@api_bp.route('/inputs', methods=['POST'])
def create_input():
    data = request.get_json()

    if not data.get('title') or not data.get('content'):
        return jsonify({'error': 'title and content are required'}), 400

    inp_type = data.get('input_type', 'text')
    if inp_type not in ['text', 'form', 'file', 'api']:
        return jsonify({'error': 'invalid input_type'}), 400

    inp = UserInput(
        title=data['title'],
        content=data['content'],
        input_type=inp_type,
        metadata=data.get('metadata')
    )

    db.session.add(inp)
    db.session.commit()

    return jsonify(inp.to_dict()), 201

@api_bp.route('/inputs/<int:id>', methods=['PUT'])
def update_input(id):
    inp = UserInput.query.get_or_404(id)
    data = request.get_json()

    if 'title' in data:
        inp.title = data['title']
    if 'content' in data:
        inp.content = data['content']
    if 'status' in data:
        inp.status = data['status']
    if 'metadata' in data:
        inp.metadata = data['metadata']

    inp.updated_at = datetime.utcnow()
    db.session.commit()

    return jsonify(inp.to_dict())

@api_bp.route('/inputs/<int:id>', methods=['DELETE'])
def delete_input(id):
    inp = UserInput.query.get_or_404(id)
    db.session.delete(inp)
    db.session.commit()
    return jsonify({'message': 'deleted'})

@api_bp.route('/inputs/search', methods=['GET'])
def search_inputs():
    query = request.args.get('q', '')
    input_type = request.args.get('type')
    status = request.args.get('status')

    q = UserInput.query
    if query:
        q = q.filter(UserInput.content.ilike(f'%{query}%'))
    if input_type:
        q = q.filter(UserInput.input_type == input_type)
    if status:
        q = q.filter(UserInput.status == status)

    results = q.order_by(UserInput.created_at.desc()).all()
    return jsonify([inp.to_dict() for inp in results])

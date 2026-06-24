"""
UI Interface for Chat Agent - Web-based chat interface.
Built with Flask backend and React-style frontend.
"""

from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
import json
import os
import sys

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.orchestrator import AgentOrchestrator
from core.llm_provider import llm_manager, ProviderFactory

app = Flask(__name__)
app.secret_key = 'agent-system-secret-key-change-in-production'
CORS(app)

# Initialize orchestrator
orchestrator = None

def get_orchestrator():
    """Get or create orchestrator instance."""
    global orchestrator
    if orchestrator is None:
        orchestrator = AgentOrchestrator()
    return orchestrator


@app.route('/api/providers', methods=['GET'])
def list_providers():
    """List available LLM providers."""
    return jsonify({
        'providers': ProviderFactory.list_providers(),
        'current': llm_manager.get_current_model()
    })


@app.route('/api/providers/configure', methods=['POST'])
def configure_provider():
    """Configure an LLM provider."""
    data = request.json
    provider_name = data.get('provider')
    api_key = data.get('api_key')
    
    if not provider_name:
        return jsonify({'error': 'Provider name required'}), 400
    
    try:
        llm_manager.configure_provider(provider_name, api_key or "")
        llm_manager.set_provider(provider_name)
        return jsonify({
            'success': True,
            'current': llm_manager.get_current_model()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/providers/set', methods=['POST'])
def set_provider():
    """Set the active LLM provider."""
    data = request.json
    provider_name = data.get('provider')
    
    if not provider_name:
        return jsonify({'error': 'Provider name required'}), 400
    
    try:
        llm_manager.set_provider(provider_name)
        return jsonify({
            'success': True,
            'current': llm_manager.get_current_model()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/')
def index():
    """Serve the main chat interface."""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages from user."""
    data = request.json
    message = data.get('message', '')
    
    if not message:
        return jsonify({'error': 'No message provided'}), 400
    
    orchestrator = get_orchestrator()
    response = orchestrator.receive_user_message(message)
    
    return jsonify({
        'response': response,
        'phase': orchestrator.current_phase
    })


@app.route('/api/start', methods=['POST'])
def start_project():
    """Start a new project."""
    orchestrator = get_orchestrator()
    greeting = orchestrator.start_new_project()
    
    return jsonify({
        'greeting': greeting,
        'phase': orchestrator.current_phase
    })


@app.route('/api/status', methods=['GET'])
def get_status():
    """Get current project status."""
    orchestrator = get_orchestrator()
    status = orchestrator.get_project_status()
    
    return jsonify(status)


@app.route('/api/requirements', methods=['POST'])
def submit_requirements():
    """Submit structured requirements."""
    data = request.json
    requirements = data.get('requirements', {})
    
    orchestrator = get_orchestrator()
    result = orchestrator.process_requirements(requirements)
    
    return jsonify({
        'result': result,
        'phase': orchestrator.current_phase
    })


@app.route('/api/planning', methods=['POST'])
def execute_planning():
    """Execute planning phase."""
    orchestrator = get_orchestrator()
    result = orchestrator.execute_planning_phase()
    
    return jsonify(result)


@app.route('/api/architecture', methods=['POST'])
def execute_architecture():
    """Execute architecture phase."""
    orchestrator = get_orchestrator()
    result = orchestrator.execute_architecture_phase()
    
    return jsonify(result)


@app.route('/api/design', methods=['POST'])
def execute_design():
    """Execute design phase."""
    orchestrator = get_orchestrator()
    result = orchestrator.execute_design_phase()
    
    return jsonify(result)


@app.route('/api/development', methods=['POST'])
def execute_development():
    """Execute development phase."""
    orchestrator = get_orchestrator()
    result = orchestrator.execute_development_phase()
    
    return jsonify({
        'features': result,
        'count': len(result)
    })


@app.route('/api/testing', methods=['POST'])
def execute_testing():
    """Execute testing phase."""
    orchestrator = get_orchestrator()
    result = orchestrator.execute_testing_phase()
    
    return jsonify(result)


@app.route('/api/pipeline', methods=['POST'])
def run_pipeline():
    """Run complete pipeline with requirements."""
    data = request.json
    requirements = data.get('requirements', {})
    
    orchestrator = get_orchestrator()
    result = orchestrator.run_full_pipeline(requirements)
    
    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

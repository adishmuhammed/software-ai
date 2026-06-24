/**
 * Software Building Agent System - Frontend JavaScript
 */

// API Base URL
const API_BASE = '';

// DOM Elements
const messagesContainer = document.getElementById('messages-container');
const messageInput = document.getElementById('message-input');
const sendBtn = document.getElementById('send-btn');
const startBtn = document.getElementById('start-btn');
const runPipelineBtn = document.getElementById('run-pipeline-btn');
const currentPhaseEl = document.getElementById('current-phase');
const agentActivityEl = document.getElementById('agent-activity');
const recentLogsEl = document.getElementById('recent-logs');

// Initialize chat on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeChat();
    setupEventListeners();
});

function initializeChat() {
    // Load initial greeting
    fetch(`${API_BASE}/api/start`, { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.greeting) {
                addMessage('assistant', data.greeting);
                updatePhase(data.phase);
            }
        })
        .catch(error => {
            console.error('Error initializing chat:', error);
        });
}

function setupEventListeners() {
    // Send button click
    sendBtn.addEventListener('click', sendMessage);
    
    // Enter key to send (Shift+Enter for new line)
    messageInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    // Start new project button
    startBtn.addEventListener('click', startNewProject);
    
    // Run full pipeline button
    runPipelineBtn.addEventListener('click', runFullPipeline);
}

function sendMessage() {
    const message = messageInput.value.trim();
    if (!message) return;
    
    // Add user message to chat
    addMessage('user', message);
    messageInput.value = '';
    
    // Show loading state
    setLoading(true);
    
    // Send to backend
    fetch(`${API_BASE}/api/chat`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ message })
    })
    .then(response => response.json())
    .then(data => {
        setLoading(false);
        if (data.response) {
            addMessage('assistant', data.response);
            if (data.phase) {
                updatePhase(data.phase);
            }
        }
    })
    .catch(error => {
        setLoading(false);
        console.error('Error sending message:', error);
        addMessage('assistant', 'Sorry, I encountered an error. Please try again.');
    });
}

function addMessage(role, content) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    const avatar = document.createElement('div');
    avatar.className = 'avatar';
    avatar.textContent = role === 'user' ? '👤' : '🤖';
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    // Parse content into paragraphs
    const paragraphs = content.split('\n\n').filter(p => p.trim());
    paragraphs.forEach(paragraph => {
        const p = document.createElement('p');
        p.textContent = paragraph;
        messageContent.appendChild(p);
    });
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(messageContent);
    messagesContainer.appendChild(messageDiv);
    
    // Scroll to bottom
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function setLoading(isLoading) {
    if (isLoading) {
        sendBtn.classList.add('loading');
        sendBtn.disabled = true;
        messageInput.disabled = true;
    } else {
        sendBtn.classList.remove('loading');
        sendBtn.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

function updatePhase(phase) {
    // Update phase indicator
    document.querySelectorAll('.phase-item').forEach(item => {
        item.classList.remove('active');
    });
    
    const activePhase = document.getElementById(`phase-${phase}`);
    if (activePhase) {
        activePhase.classList.add('active');
    }
    
    // Update status panel
    currentPhaseEl.textContent = phase.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase());
    
    // Log phase change
    addLogEntry(`Phase changed to: ${phase}`);
}

function startNewProject() {
    if (!confirm('Start a new project? This will clear the current conversation.')) {
        return;
    }
    
    fetch(`${API_BASE}/api/start`, { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.greeting) {
                messagesContainer.innerHTML = '';
                addMessage('assistant', data.greeting);
                updatePhase(data.phase);
                addAgentActivity('Chat Agent', 'Started new project session');
            }
        })
        .catch(error => {
            console.error('Error starting new project:', error);
        });
}

function runFullPipeline() {
    const requirements = {
        introduction: {
            purpose: "Build a comprehensive software solution",
            scope: "Full-stack web application"
        },
        overall_description: {
            product_perspective: "Standalone web application",
            user_classes_characteristics: ["End users", "Administrators"],
            design_constraints: ["Modern web technologies", "Responsive design"],
            assumptions_dependencies: ["Internet connectivity required"]
        },
        system_features: [
            {
                name: "User Authentication",
                description: "Secure user login and registration system"
            },
            {
                name: "Data Management",
                description: "CRUD operations for core business data"
            },
            {
                name: "Reporting Dashboard",
                description: "Visual analytics and reporting features"
            }
        ],
        constraints: ["Must be accessible via web browser"],
        assumptions: ["Users have basic computer literacy"]
    };
    
    setLoading(true);
    addMessage('assistant', 'Running full development pipeline... This may take a moment.');
    
    fetch(`${API_BASE}/api/pipeline`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ requirements })
    })
    .then(response => response.json())
    .then(data => {
        setLoading(false);
        
        // Display pipeline results
        let resultMessage = '✅ Pipeline completed successfully!\n\n';
        
        if (data.phases) {
            resultMessage += '**Phases Completed:**\n';
            
            if (data.phases.requirements) {
                resultMessage += '• Requirements: Processed\n';
                addAgentActivity('SRS Agent', 'Requirements analyzed and documented');
            }
            
            if (data.phases.planning) {
                resultMessage += '• Planning: Team allocated and tasks assigned\n';
                addAgentActivity('Project Manager', 'Project plan created');
            }
            
            if (data.phases.architecture) {
                resultMessage += '• Architecture: System designed\n';
                addAgentActivity('Architect Agent', 'Architecture documentation created');
            }
            
            if (data.phases.design) {
                resultMessage += '• Design: UI/UX completed\n';
                addAgentActivity('Designer Agent', 'Design specifications ready');
            }
            
            if (data.phases.development) {
                resultMessage += `• Development: ${data.phases.development.count || 0} features implemented\n`;
                addAgentActivity('Developer Agent', 'Code implementation complete');
            }
            
            if (data.phases.testing) {
                resultMessage += '• Testing: Quality assurance passed\n';
                addAgentActivity('Tester Agent', 'All tests executed');
            }
        }
        
        if (data.final_status) {
            resultMessage += `\n**Final Status:** ${data.final_status.phase}`;
        }
        
        addMessage('assistant', resultMessage);
        updatePhase(data.final_status?.phase || 'completed');
    })
    .catch(error => {
        setLoading(false);
        console.error('Error running pipeline:', error);
        addMessage('assistant', 'Error running pipeline. Please check the console for details.');
    });
}

function addAgentActivity(agentName, action) {
    const activityItem = document.createElement('div');
    activityItem.className = 'activity-item';
    
    const timestamp = new Date().toLocaleTimeString();
    
    activityItem.innerHTML = `
        <div class="agent-name">${agentName}</div>
        <div class="action">${action}</div>
        <div class="timestamp">${timestamp}</div>
    `;
    
    agentActivityEl.insertBefore(activityItem, agentActivityEl.firstChild);
    
    // Keep only last 10 activities
    while (agentActivityEl.children.length > 10) {
        agentActivityEl.removeChild(agentActivityEl.lastChild);
    }
}

function addLogEntry(log) {
    const logEntry = document.createElement('div');
    logEntry.className = 'log-entry';
    logEntry.textContent = `[${new Date().toLocaleTimeString()}] ${log}`;
    
    recentLogsEl.insertBefore(logEntry, recentLogsEl.firstChild);
    
    // Keep only last 20 logs
    while (recentLogsEl.children.length > 20) {
        recentLogsEl.removeChild(recentLogsEl.lastChild);
    }
}

// Poll for status updates every 30 seconds
setInterval(() => {
    fetch(`${API_BASE}/api/status`)
        .then(response => response.json())
        .then(data => {
            if (data.phase) {
                updatePhase(data.phase);
            }
        })
        .catch(error => {
            console.error('Error polling status:', error);
        });
}, 30000);

// ==================== Provider Management ====================

const providerModal = document.getElementById('provider-modal');
const providerSelect = document.getElementById('provider-select');
const apiKeySection = document.getElementById('api-key-section');
const apiKeyInput = document.getElementById('api-key-input');
const apiKeyHint = document.getElementById('api-key-hint');
const regionSection = document.getElementById('region-section');
const regionSelect = document.getElementById('region-select');
const modalCurrentProvider = document.getElementById('modal-current-provider');
const currentProviderEl = document.getElementById('current-provider');

// Load providers on page load
loadProviders();

function loadProviders() {
    fetch(`${API_BASE}/api/providers`)
        .then(response => response.json())
        .then(data => {
            if (data.current) {
                modalCurrentProvider.textContent = data.current;
                if (currentProviderEl) {
                    currentProviderEl.textContent = data.current.split(' - ')[0] || 'Mock';
                }
            }
        })
        .catch(error => {
            console.error('Error loading providers:', error);
        });
}

document.getElementById('provider-settings-btn').addEventListener('click', () => {
    providerModal.style.display = 'flex';
    loadProviders();
});

function closeProviderModal() {
    providerModal.style.display = 'none';
}

function onProviderChange() {
    const selectedProvider = providerSelect.value;
    
    // Hide all optional sections first
    apiKeySection.style.display = 'none';
    regionSection.style.display = 'none';
    
    // Show API key input for non-mock providers
    if (selectedProvider !== 'mock') {
        apiKeySection.style.display = 'block';
        apiKeyHint.textContent = `Enter your ${selectedProvider.charAt(0).toUpperCase() + selectedProvider.slice(1)} API key`;
    }
    
    // Show region selector for Xiaomi
    if (selectedProvider === 'xiaomi') {
        regionSection.style.display = 'block';
    }
}

function saveProviderSettings() {
    const selectedProvider = providerSelect.value;
    const apiKey = apiKeyInput.value.trim();
    const region = regionSelect.value;
    
    setLoading(true);
    
    // Configure provider
    fetch(`${API_BASE}/api/providers/configure`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            provider: selectedProvider,
            api_key: apiKey,
            region: region
        })
    })
    .then(response => response.json())
    .then(data => {
        setLoading(false);
        
        if (data.success) {
            modalCurrentProvider.textContent = data.current;
            if (currentProviderEl) {
                currentProviderEl.textContent = data.current.split(' - ')[0] || 'Mock';
            }
            addMessage('assistant', `✅ LLM Provider changed to: ${data.current}`);
            closeProviderModal();
        } else {
            alert('Error: ' + (data.error || 'Failed to configure provider'));
        }
    })
    .catch(error => {
        setLoading(false);
        console.error('Error configuring provider:', error);
        alert('Error configuring provider. Please try again.');
    });
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target === providerModal) {
        closeProviderModal();
    }
}

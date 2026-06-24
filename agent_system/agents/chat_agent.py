"""
Chat Agent - The primary interface for user communication.
- Communicates with user on requirement gathering, issues, notifications, and guidance
- This is the only way for users to communicate with the system
- Talks like the user is a client of the system
"""

from typing import Dict, Any, List, Optional
from core.base_agent import BaseAgent


class ChatAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("chat_agent", storage_dir)
        self.conversation_history: List[Dict[str, str]] = []
        self.current_session_id: Optional[str] = None
    
    def greet_user(self) -> str:
        """Greet the user and introduce the system."""
        greeting = (
            "Hello! Welcome to our Software Building Agent System. "
            "I'm your personal assistant here to help you bring your software ideas to life. "
            "Whether you need a new application, website, or any software solution, "
            "I'm here to understand your requirements and guide you through the entire process.\n\n"
            "How can I help you today? Please tell me about your project idea!"
        )
        self.write_to_notepad(f"Session started: {greeting[:100]}...", "session")
        return greeting
    
    def receive_message(self, user_message: str) -> str:
        """Receive a message from the user and process it."""
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
            "timestamp": self._get_timestamp()
        })
        
        # Process the message and generate response
        response = self._process_user_message(user_message)
        
        self.conversation_history.append({
            "role": "assistant",
            "content": response,
            "timestamp": self._get_timestamp()
        })
        
        return response
    
    def _process_user_message(self, message: str) -> str:
        """Process user message and determine appropriate response."""
        message_lower = message.lower()
        
        # Check if user is starting a new project
        if any(word in message_lower for word in ["build", "create", "make", "develop", "project", "application", "app", "website"]):
            return self._start_requirement_gathering(message)
        
        # Check if user has questions
        elif "?" in message:
            return self._answer_question(message)
        
        # Check if user is providing requirements
        elif self._has_requirements_context():
            return self._collect_requirements(message)
        
        # Default response
        else:
            return (
                "Thank you for your message! To better assist you, could you please tell me more about:\n"
                "1. What type of software you'd like to build?\n"
                "2. What problem should it solve?\n"
                "3. Who will be using this software?\n\n"
                "Feel free to share as much detail as you're comfortable with!"
            )
    
    def _start_requirement_gathering(self, initial_message: str) -> str:
        """Start the requirement gathering process."""
        self.write_to_notepad(f"New project inquiry: {initial_message[:200]}", "requirements")
        
        response = (
            "Excellent! I'm excited to help you build your software project. "
            "To ensure we create exactly what you need, I'll need to gather some detailed requirements.\n\n"
            "Let me connect you with our Requirements Analysis team. They may have some questions to clarify your needs.\n\n"
            "To get started, could you please describe:\n"
            "• The main purpose of your software\n"
            "• Your target users\n"
            "• Key features you envision\n"
            "• Any specific technical requirements or preferences\n"
            "• Your timeline and budget expectations (if you have any)\n\n"
            "The more details you provide, the better we can serve you!"
        )
        
        self.add_todo("Forward requirements to SRS Agent", "high", "pending")
        return response
    
    def _collect_requirements(self, message: str) -> str:
        """Collect requirements from the user."""
        self.write_to_notepad(f"Requirement update: {message[:200]}", "requirements")
        
        response = (
            "Thank you for providing those details! I'm documenting everything carefully.\n\n"
            "Our Requirements team is analyzing your inputs. They might come back with some clarifying questions "
            "to ensure we capture all your needs accurately.\n\n"
            "Is there anything else you'd like to add or any questions you have about the process?"
        )
        
        return response
    
    def _answer_question(self, question: str) -> str:
        """Answer user questions."""
        # This would typically involve querying knowledge base or other agents
        self.write_to_notepad(f"User question: {question[:200]}", "questions")
        
        response = (
            "That's a great question! Let me provide you with some information.\n\n"
            "Our system uses a team of specialized AI agents to handle different aspects of software development:\n"
            "• Requirements Analysis\n"
            "• Architecture Design\n"
            "• UI/UX Design\n"
            "• Development\n"
            "• Testing\n\n"
            "Each agent is an expert in their field, ensuring high-quality results.\n\n"
            "Is there something specific you'd like to know more about?"
        )
        
        return response
    
    def _has_requirements_context(self) -> bool:
        """Check if we're in a requirements gathering context."""
        recent_messages = self.conversation_history[-5:]
        return any(
            "requirement" in msg.get("content", "").lower() or 
            "feature" in msg.get("content", "").lower()
            for msg in recent_messages
        )
    
    def forward_to_srs_agent(self, requirements: Dict[str, Any]) -> str:
        """Forward collected requirements to SRS Agent."""
        self.write_to_notepad(f"Requirements forwarded to SRS: {str(requirements)[:300]}", "handoff")
        self.add_todo("Wait for SRS Agent feedback", "high", "pending")
        return "Requirements forwarded to SRS Agent for analysis."
    
    def receive_from_srs_agent(self, message: str, questions: List[str] = None) -> str:
        """Receive feedback from SRS Agent."""
        if questions:
            response = (
                "Our Requirements team has reviewed your specifications and they're looking great! "
                "To ensure everything is perfect, could you please clarify the following:\n\n"
            )
            for i, question in enumerate(questions, 1):
                response += f"{i}. {question}\n"
            
            response += "\nOnce you provide these details, we can finalize your requirements document."
        else:
            response = message
        
        self.write_to_notepad(f"Received from SRS: {message[:200]}", "handoff")
        return response
    
    def notify_user(self, notification_type: str, message: str) -> str:
        """Send notifications to the user."""
        self.write_to_notepad(f"Notification ({notification_type}): {message[:200]}", "notifications")
        
        prefixes = {
            "info": "📌 Information:",
            "success": "✅ Success:",
            "warning": "⚠️ Notice:",
            "error": "❌ Issue:",
            "progress": "📊 Progress Update:"
        }
        
        prefix = prefixes.get(notification_type, "📢")
        return f"{prefix} {message}"
    
    def get_conversation_history(self) -> List[Dict[str, str]]:
        """Get the conversation history."""
        return self.conversation_history
    
    def clear_conversation(self):
        """Clear conversation history for new session."""
        self.conversation_history = []
        self.current_session_id = None
        self.clear_todo_list()
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def execute_task(self, **kwargs) -> str:
        """Execute chat agent task - handle user communication."""
        self.before_task()
        
        action = kwargs.get("action", "greet")
        
        if action == "greet":
            result = self.greet_user()
        elif action == "receive_message":
            result = self.receive_message(kwargs.get("message", ""))
        elif action == "notify":
            result = self.notify_user(
                kwargs.get("notification_type", "info"),
                kwargs.get("message", "")
            )
        else:
            result = "How can I assist you today?"
        
        self.after_task()
        return result

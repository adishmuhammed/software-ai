"""
Architect Agent - System architecture design agent.
- Designs ER diagrams, flowcharts, epics and user stories
- Ensures architecture is consistent
- Writes context instructions useful for developers
"""

from typing import Dict, Any, List, Optional
from core.base_agent import BaseAgent


class ArchitectAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("architect_agent", storage_dir)
        self.architecture_designs: Dict[str, Any] = {}
        self.er_diagrams: List[Dict[str, Any]] = []
        self.flowcharts: List[Dict[str, Any]] = []
        self.user_stories: List[Dict[str, Any]] = []
        self.epics: List[Dict[str, Any]] = []
        self.context_instructions: List[str] = []
    
    def receive_task(self, task: Dict[str, Any], srs_document: Dict[str, Any]) -> str:
        """Receive architecture design task from Project Manager."""
        self.before_task()
        
        self.write_to_notepad(f"Received architecture task: {task.get('name', 'Unnamed')}", "tasks")
        self.add_todo("Analyze requirements", "high", "pending")
        self.add_todo("Design system architecture", "high", "pending")
        self.add_todo("Create ER diagrams", "high", "pending")
        self.add_todo("Create flowcharts", "medium", "pending")
        self.add_todo("Write user stories and epics", "medium", "pending")
        self.add_todo("Document context instructions", "low", "pending")
        
        result = f"Architecture task received: {task.get('name', 'System Architecture Design')}"
        
        self.after_task()
        return result
    
    def analyze_requirements(self, srs_document: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze SRS document to understand architectural requirements."""
        self.before_task()
        
        analysis = {
            "functional_requirements": [],
            "non_functional_requirements": [],
            "data_requirements": [],
            "integration_requirements": [],
            "constraints": []
        }
        
        sections = srs_document.get("sections", {})
        
        # Extract functional requirements
        system_features = sections.get("3_system_features", [])
        analysis["functional_requirements"] = system_features
        
        # Extract non-functional requirements
        nfr = sections.get("5_non_functional_requirements", {})
        analysis["non_functional_requirements"] = nfr
        
        # Extract constraints
        constraints = sections.get("2_overall_description", {}).get("design_constraints", [])
        analysis["constraints"] = constraints
        
        self.write_to_notepad(
            f"Analyzed requirements: {len(analysis['functional_requirements'])} features identified",
            "analysis"
        )
        
        self.after_task()
        return analysis
    
    def design_system_architecture(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Design the overall system architecture."""
        self.before_task()
        
        architecture = {
            "architecture_style": "Layered Architecture",
            "components": [],
            "layers": [
                {
                    "name": "Presentation Layer",
                    "responsibility": "Handle user interface and user interactions",
                    "technologies": ["React/Vue.js", "HTML5", "CSS3"]
                },
                {
                    "name": "Application Layer",
                    "responsibility": "Business logic and application workflows",
                    "technologies": ["Node.js/Python", "Express/FastAPI"]
                },
                {
                    "name": "Data Access Layer",
                    "responsibility": "Data persistence and retrieval",
                    "technologies": ["ORM", "Database drivers"]
                },
                {
                    "name": "Data Layer",
                    "responsibility": "Data storage",
                    "technologies": ["PostgreSQL/MySQL", "Redis"]
                }
            ],
            "external_interfaces": [],
            "security_considerations": [],
            "scalability_approach": "Horizontal scaling with load balancing"
        }
        
        # Add components based on features
        for feature in analysis.get("functional_requirements", []):
            component = {
                "name": feature.get("name", "Unknown Feature"),
                "type": "business_component",
                "responsibilities": [feature.get("description", "")],
                "dependencies": []
            }
            architecture["components"].append(component)
        
        self.architecture_designs["system_architecture"] = architecture
        self.write_to_notepad("System architecture designed with layered approach", "architecture")
        
        self.after_task()
        return architecture
    
    def create_er_diagram(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create Entity-Relationship diagrams."""
        self.before_task()
        
        er_diagrams = []
        
        # Identify entities from requirements
        entities = self._identify_entities(analysis)
        
        # Create ER diagram
        er_diagram = {
            "title": "System ER Diagram",
            "entities": entities,
            "relationships": self._identify_relationships(entities),
            "cardinality_notes": []
        }
        
        er_diagrams.append(er_diagram)
        self.er_diagrams = er_diagrams
        
        self.write_to_notepad(f"Created ER diagram with {len(entities)} entities", "er_diagram")
        
        self.after_task()
        return er_diagrams
    
    def _identify_entities(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify entities from requirements analysis."""
        # Common entities that would be identified
        entities = [
            {
                "name": "User",
                "attributes": ["id", "username", "email", "password_hash", "created_at"],
                "primary_key": "id"
            },
            {
                "name": "Session",
                "attributes": ["id", "user_id", "token", "expires_at"],
                "primary_key": "id"
            }
        ]
        
        # Add feature-specific entities
        for feature in analysis.get("functional_requirements", []):
            entity_name = feature.get("name", "").replace(" ", "")
            if entity_name:
                entities.append({
                    "name": entity_name,
                    "attributes": ["id", "created_at", "updated_at"],
                    "primary_key": "id"
                })
        
        return entities
    
    def _identify_relationships(self, entities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Identify relationships between entities."""
        relationships = []
        
        # User has many Sessions
        relationships.append({
            "from_entity": "User",
            "to_entity": "Session",
            "relationship": "one-to-many",
            "description": "A user can have multiple sessions"
        })
        
        return relationships
    
    def create_flowcharts(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create flowcharts for system processes."""
        self.before_task()
        
        flowcharts = []
        
        # Create flowchart for each major feature
        for feature in analysis.get("functional_requirements", []):
            flowchart = {
                "title": f"Flowchart: {feature.get('name', 'Process')}",
                "nodes": [
                    {"id": 1, "type": "start", "label": "Start"},
                    {"id": 2, "type": "process", "label": "Receive Request"},
                    {"id": 3, "type": "decision", "label": "Validate Input?"},
                    {"id": 4, "type": "process", "label": "Process Business Logic"},
                    {"id": 5, "type": "process", "label": "Update Database"},
                    {"id": 6, "type": "end", "label": "Return Response"},
                    {"id": 7, "type": "end", "label": "Return Error"}
                ],
                "edges": [
                    {"from": 1, "to": 2},
                    {"from": 2, "to": 3},
                    {"from": 3, "to": 4, "condition": "Yes"},
                    {"from": 3, "to": 7, "condition": "No"},
                    {"from": 4, "to": 5},
                    {"from": 5, "to": 6}
                ]
            }
            flowcharts.append(flowchart)
        
        self.flowcharts = flowcharts
        self.write_to_notepad(f"Created {len(flowcharts)} flowcharts", "flowcharts")
        
        self.after_task()
        return flowcharts
    
    def create_user_stories(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create user stories and epics."""
        self.before_task()
        
        user_stories = []
        epics = []
        
        # Create epics from major features
        for i, feature in enumerate(analysis.get("functional_requirements", [])):
            epic = {
                "id": f"EPIC-{i+1:03d}",
                "title": feature.get("name", "Unnamed Feature"),
                "description": feature.get("description", ""),
                "priority": "high",
                "status": "backlog"
            }
            epics.append(epic)
            
            # Create user stories for each epic
            user_story = {
                "id": f"US-{i+1:03d}-01",
                "epic_id": epic["id"],
                "title": f"Implement {feature.get('name', 'feature')}",
                "description": (
                    f"As a user,\n"
                    f"I want to {feature.get('description', 'use this feature')},\n"
                    f"So that I can achieve my goal."
                ),
                "acceptance_criteria": [
                    f"Feature {feature.get('name', '')} is functional",
                    "User can complete the intended action",
                    "System handles errors gracefully"
                ],
                "priority": "high",
                "story_points": 8,
                "status": "backlog"
            }
            user_stories.append(user_story)
        
        self.user_stories = user_stories
        self.epics = epics
        
        self.write_to_notepad(
            f"Created {len(epics)} epics and {len(user_stories)} user stories",
            "user_stories"
        )
        
        self.after_task()
        return user_stories
    
    def write_context_instructions(self, architecture: Dict[str, Any]) -> List[str]:
        """Write context instructions for developers."""
        self.before_task()
        
        instructions = [
            "# Development Context Instructions\n\n",
            "## Architecture Overview\n",
            f"This project uses a {architecture.get('architecture_style', 'Layered')} architecture.\n",
            "\n## Technology Stack\n",
            "- Frontend: React/Vue.js with TypeScript\n",
            "- Backend: Node.js/Python with Express/FastAPI\n",
            "- Database: PostgreSQL with Redis caching\n",
            "\n## Coding Standards\n",
            "1. Follow SOLID principles\n",
            "2. Write unit tests for all business logic\n",
            "3. Use meaningful variable and function names\n",
            "4. Document all public APIs\n",
            "5. Handle errors gracefully with proper logging\n",
            "\n## Security Guidelines\n",
            "1. Validate all user inputs\n",
            "2. Use parameterized queries to prevent SQL injection\n",
            "3. Implement proper authentication and authorization\n",
            "4. Hash passwords using bcrypt or similar\n",
            "5. Use HTTPS for all communications\n",
            "\n## Performance Considerations\n",
            "1. Implement caching where appropriate\n",
            "2. Use database indexing strategically\n",
            "3. Optimize database queries\n",
            "4. Implement pagination for large datasets\n",
            "\n## Deployment Notes\n",
            "1. Use environment variables for configuration\n",
            "2. Implement health check endpoints\n",
            "3. Set up proper logging and monitoring\n",
            "4. Use containerization (Docker) for deployment\n"
        ]
        
        self.context_instructions = instructions
        self.write_to_notepad("Context instructions written for developers", "instructions")
        
        self.after_task()
        return instructions
    
    def compile_architecture_document(self) -> Dict[str, Any]:
        """Compile complete architecture documentation."""
        self.before_task()
        
        document = {
            "title": "System Architecture Documentation",
            "version": "1.0",
            "date": self._get_timestamp(),
            "sections": {
                "overview": self.architecture_designs.get("system_architecture", {}),
                "er_diagrams": self.er_diagrams,
                "flowcharts": self.flowcharts,
                "user_stories": self.user_stories,
                "epics": self.epics,
                "context_instructions": self.context_instructions
            }
        }
        
        self.write_to_notepad("Architecture documentation compiled", "documentation")
        
        self.after_task()
        return document
    
    def execute_task(self, **kwargs) -> Any:
        """Execute architect agent task."""
        task_type = kwargs.get("task_type", "design")
        
        if task_type == "receive":
            return self.receive_task(
                kwargs.get("task", {}),
                kwargs.get("srs_document", {})
            )
        elif task_type == "analyze":
            return self.analyze_requirements(kwargs.get("srs_document", {}))
        elif task_type == "design_architecture":
            return self.design_system_architecture(kwargs.get("analysis", {}))
        elif task_type == "create_er":
            return self.create_er_diagram(kwargs.get("analysis", {}))
        elif task_type == "create_flowcharts":
            return self.create_flowcharts(kwargs.get("analysis", {}))
        elif task_type == "create_stories":
            return self.create_user_stories(kwargs.get("analysis", {}))
        elif task_type == "write_instructions":
            return self.write_context_instructions(kwargs.get("architecture", {}))
        elif task_type == "compile_document":
            return self.compile_architecture_document()
        else:
            return "Unknown task type"
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

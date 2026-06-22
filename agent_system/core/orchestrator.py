"""
Agent Orchestrator - Coordinates all agents in the system.
Manages communication between agents and workflow execution.
"""

from typing import Dict, Any, List, Optional
from agents.chat_agent import ChatAgent
from agents.srs_agent import SRSAgent
from agents.research_agent import ResearchAgent
from agents.project_manager_agent import ProjectManagerAgent
from agents.architect_agent import ArchitectAgent
from agents.designer_agent import DesignerAgent
from agents.developer_agent import DeveloperAgent
from agents.tester_agent import TesterAgent


class AgentOrchestrator:
    """Main orchestrator that coordinates all agents."""
    
    def __init__(self, storage_dir: str = "storage"):
        self.storage_dir = storage_dir
        
        # Initialize all agents
        self.chat_agent = ChatAgent(storage_dir)
        self.srs_agent = SRSAgent(storage_dir)
        self.research_agent = ResearchAgent(storage_dir)
        self.pm_agent = ProjectManagerAgent(storage_dir)
        self.architect_agent = ArchitectAgent(storage_dir)
        self.designer_agent = DesignerAgent(storage_dir)
        self.developer_agent = DeveloperAgent(storage_dir)
        self.tester_agent = TesterAgent(storage_dir)
        
        self.current_phase = "initiation"
        self.project_data: Dict[str, Any] = {}
    
    def start_new_project(self) -> str:
        """Start a new project with greeting from Chat Agent."""
        return self.chat_agent.execute_task(action="greet")
    
    def receive_user_message(self, message: str) -> str:
        """Receive and process user message through Chat Agent."""
        response = self.chat_agent.receive_message(message)
        
        # Check if we need to trigger other agents based on conversation
        if self.current_phase == "initiation" and any(
            word in message.lower() for word in ["build", "create", "make", "develop", "project"]
        ):
            self.current_phase = "requirements_gathering"
        
        return response
    
    def process_requirements(self, requirements: Dict[str, Any]) -> str:
        """Process requirements through SRS and Research agents."""
        # Forward to SRS Agent
        self.srs_agent.receive_requirements(requirements)
        
        # Analyze requirements
        is_complete, issues = self.srs_agent.analyze_requirements()
        
        if not is_complete:
            # Generate clarification questions
            questions = self.srs_agent.generate_clarification_questions(issues)
            
            # Request research on unclear topics
            if issues:
                topics_to_research = [issue.split(":")[-1].strip() for issue in issues[:3]]
                self.research_agent.receive_research_request(topics_to_research)
            
            # Send questions back to user via Chat Agent
            response = self.chat_agent.receive_from_srs_agent(
                "We need some clarifications on your requirements.",
                questions
            )
            return response
        
        # Requirements are complete, create SRS document
        srs_document = self.srs_agent.create_srs_document()
        
        # Verify with PM Agent
        verified, feedback = self.pm_agent.verify_srs(srs_document)
        
        if verified:
            self.srs_agent.finalize_srs()
            self.project_data["srs"] = srs_document
            self.current_phase = "planning"
            return "Requirements finalized! Moving to project planning phase."
        else:
            return f"SRS needs revision: {feedback}"
    
    def execute_planning_phase(self) -> Dict[str, Any]:
        """Execute project planning phase."""
        if "srs" not in self.project_data:
            return {"error": "SRS document not available"}
        
        # PM approves SRS
        self.pm_agent.approve_srs(self.project_data["srs"])
        
        # Determine team size
        team = self.pm_agent.determine_team_size()
        
        # Break down tasks
        tasks = self.pm_agent.break_down_tasks()
        
        # Create timeline
        timeline = self.pm_agent.create_timeline()
        
        # Assign tasks
        assignments = self.pm_agent.assign_tasks_to_agents()
        
        self.current_phase = "execution"
        
        return {
            "team_allocation": team,
            "tasks": tasks,
            "timeline": timeline,
            "assignments": assignments
        }
    
    def execute_architecture_phase(self) -> Dict[str, Any]:
        """Execute architecture design phase."""
        # Receive task
        architecture_task = {
            "id": 1,
            "name": "System Architecture Design",
            "phase": "architecture"
        }
        
        self.architect_agent.receive_task(architecture_task, self.project_data.get("srs", {}))
        
        # Analyze requirements
        analysis = self.architect_agent.analyze_requirements(self.project_data.get("srs", {}))
        
        # Design architecture
        architecture = self.architect_agent.design_system_architecture(analysis)
        
        # Create ER diagrams
        er_diagrams = self.architect_agent.create_er_diagram(analysis)
        
        # Create flowcharts
        flowcharts = self.architect_agent.create_flowcharts(analysis)
        
        # Create user stories
        user_stories = self.architect_agent.create_user_stories(analysis)
        
        # Write context instructions
        instructions = self.architect_agent.write_context_instructions(architecture)
        
        # Compile document
        architecture_doc = self.architect_agent.compile_architecture_document()
        
        self.project_data["architecture"] = architecture_doc
        
        return architecture_doc
    
    def execute_design_phase(self) -> Dict[str, Any]:
        """Execute UI/UX design phase."""
        design_task = {
            "id": 2,
            "name": "UI/UX Design",
            "phase": "design"
        }
        
        self.designer_agent.receive_task(design_task, self.project_data.get("architecture", {}))
        
        # Analyze requirements
        analysis = self.designer_agent.analyze_requirements(
            self.project_data.get("srs", {}),
            self.project_data.get("architecture", {}).get("user_stories", [])
        )
        
        # Create wireframes
        wireframes = self.designer_agent.create_wireframes(analysis)
        
        # Design mockups
        mockups = self.designer_agent.design_mockups(wireframes)
        
        # Create style guide
        style_guide = self.designer_agent.create_style_guide()
        
        # Define principles
        principles = self.designer_agent.define_design_principles()
        
        # Prepare handoff
        design_doc = self.designer_agent.prepare_developer_handoff()
        
        # Quality check
        quality = self.designer_agent.ensure_design_quality()
        
        self.project_data["design"] = design_doc
        
        return design_doc
    
    def execute_development_phase(self) -> List[Dict[str, Any]]:
        """Execute development phase."""
        implemented_features = []
        
        # Get development tasks from PM
        dev_tasks = self.pm_agent.give_orders("developer")
        
        for task in dev_tasks:
            # Receive task
            self.developer_agent.receive_task(
                task,
                self.project_data.get("architecture", {}),
                self.project_data.get("design", {})
            )
            
            # Implement feature
            implementation = self.developer_agent.implement_feature(
                task,
                self.project_data.get("architecture", {}),
                self.project_data.get("design", {})
            )
            
            # Write unit tests
            tests = self.developer_agent.write_unit_tests(implementation)
            
            # Verify code quality
            quality = self.developer_agent.verify_code_quality(implementation)
            
            implemented_features.append(implementation)
        
        self.project_data["implemented_features"] = implemented_features
        
        return implemented_features
    
    def execute_testing_phase(self) -> Dict[str, Any]:
        """Execute testing phase."""
        # Receive task
        test_task = {
            "id": 99,
            "name": "Quality Assurance Testing",
            "phase": "testing"
        }
        
        self.tester_agent.receive_task(test_task, self.project_data.get("implemented_features", []))
        
        # Analyze project
        analysis = self.tester_agent.analyze_project(
            self.project_data.get("architecture", {}),
            self.project_data.get("implemented_features", [])
        )
        
        # Create test plan
        test_plan = self.tester_agent.create_test_plan(analysis)
        
        # Create automated tests
        test_suites = self.tester_agent.create_automated_tests(analysis)
        
        # Create UI tests
        ui_tests = self.tester_agent.create_ui_tests(self.project_data.get("design", {}))
        
        # Execute tests
        test_results = self.tester_agent.execute_tests(test_suites)
        
        # Final verification
        verification = self.tester_agent.ensure_no_bugs(test_results)
        
        self.project_data["test_results"] = test_results
        self.project_data["verification"] = verification
        
        return {
            "test_plan": test_plan,
            "test_results": test_results,
            "verification": verification
        }
    
    def get_project_status(self) -> Dict[str, Any]:
        """Get current project status."""
        return {
            "phase": self.current_phase,
            "progress": self.pm_agent.track_progress(),
            "data_available": list(self.project_data.keys())
        }
    
    def run_full_pipeline(self, user_requirements: Dict[str, Any]) -> Dict[str, Any]:
        """Run the complete agent pipeline from requirements to testing."""
        results = {
            "phases": {},
            "final_status": None
        }
        
        # Phase 1: Requirements
        results["phases"]["requirements"] = self.process_requirements(user_requirements)
        
        # Phase 2: Planning
        results["phases"]["planning"] = self.execute_planning_phase()
        
        # Phase 3: Architecture
        results["phases"]["architecture"] = self.execute_architecture_phase()
        
        # Phase 4: Design
        results["phases"]["design"] = self.execute_design_phase()
        
        # Phase 5: Development
        results["phases"]["development"] = self.execute_development_phase()
        
        # Phase 6: Testing
        results["phases"]["testing"] = self.execute_testing_phase()
        
        # Final status
        results["final_status"] = self.get_project_status()
        
        return results

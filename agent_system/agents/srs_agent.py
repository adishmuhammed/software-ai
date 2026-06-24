"""
SRS Agent - Software Requirements Specification Agent.
- Gets info from chat agent and analyzes requirements
- Uses research agent to study each section of requirement
- Makes chat agent ask questions and gather info from user to make SRS complete
- Does not make any unclear SRS statements
- Uses SRS standards to make the finalized SRS document
- Asks project manager agent for verification that the SRS can be implemented
"""

from typing import Dict, Any, List, Optional, Tuple
from core.base_agent import BaseAgent


class SRSAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("srs_agent", storage_dir)
        self.current_requirements: Dict[str, Any] = {}
        self.srs_document: Dict[str, Any] = {}
        self.clarification_questions: List[str] = []
        self.research_findings: List[Dict[str, Any]] = []
    
    def receive_requirements(self, requirements: Dict[str, Any]) -> str:
        """Receive requirements from Chat Agent."""
        self.before_task()
        
        self.current_requirements = requirements
        self.write_to_notepad(f"Received requirements: {str(requirements)[:300]}", "requirements")
        self.add_todo("Analyze requirements completeness", "high", "pending")
        self.add_todo("Identify unclear statements", "high", "pending")
        self.add_todo("Request research on ambiguous sections", "medium", "pending")
        
        result = "Requirements received. Beginning analysis..."
        
        self.after_task()
        return result
    
    def analyze_requirements(self) -> Tuple[bool, List[str]]:
        """
        Analyze requirements for completeness and clarity.
        Returns: (is_complete, list_of_issues)
        """
        self.before_task()
        
        issues = []
        is_complete = True
        
        # Check for required sections per SRS standards
        required_sections = [
            "introduction",
            "overall_description",
            "system_features",
            "user_characteristics",
            "constraints",
            "assumptions"
        ]
        
        for section in required_sections:
            if section not in self.current_requirements or not self.current_requirements[section]:
                issues.append(f"Missing or empty section: {section}")
                is_complete = False
        
        # Check for unclear statements
        unclear_patterns = [
            "maybe", "possibly", "might", "could be", "etc", "and so on",
            "user-friendly", "fast", "efficient", "good", "better"
        ]
        
        def check_text_for_clarity(text: str, path: str = ""):
            if isinstance(text, str):
                text_lower = text.lower()
                for pattern in unclear_patterns:
                    if pattern in text_lower:
                        issues.append(f"Unclear statement at {path}: '{text[:100]}...' contains vague term '{pattern}'")
            elif isinstance(text, dict):
                for key, value in text.items():
                    check_text_for_clarity(value, f"{path}.{key}" if path else key)
            elif isinstance(text, list):
                for i, item in enumerate(text):
                    check_text_for_clarity(item, f"{path}[{i}]")
        
        check_text_for_clarity(self.current_requirements)
        
        # Record issues in problem list if found
        for issue in issues:
            self.append_problem(
                problem=issue,
                mistake="Incomplete or unclear requirement detected",
                reason="Requirements must be specific, measurable, and unambiguous per SRS standards"
            )
        
        if issues:
            self.write_to_notepad(f"Analysis found {len(issues)} issues", "analysis")
            self.add_todo("Generate clarification questions", "high", "pending")
        else:
            self.write_to_notepad("Requirements analysis complete - no issues found", "analysis")
        
        self.after_task()
        return is_complete, issues
    
    def generate_clarification_questions(self, issues: List[str]) -> List[str]:
        """Generate specific questions to clarify unclear requirements."""
        self.before_task()
        
        questions = []
        
        for issue in issues:
            if "Missing or empty section" in issue:
                section = issue.split(": ")[-1].replace("_", " ")
                questions.append(f"Could you please provide details for the {section} section?")
            
            elif "Unclear statement" in issue:
                # Extract the vague part
                questions.append(f"We noticed some vague language in your requirements. Could you please be more specific about the mentioned feature?")
        
        self.clarification_questions = questions
        self.write_to_notepad(f"Generated {len(questions)} clarification questions", "questions")
        
        self.after_task()
        return questions
    
    def request_research(self, topics: List[str]) -> List[Dict[str, Any]]:
        """Request research on specific topics from Research Agent."""
        self.before_task()
        
        self.add_todo("Wait for research results", "medium", "pending")
        
        # This would typically call the Research Agent
        # For now, we'll simulate the research findings
        research_results = []
        for topic in topics:
            finding = {
                "topic": topic,
                "findings": f"Research completed on {topic}",
                "sources": ["industry_standards", "best_practices"],
                "recommendations": []
            }
            research_results.append(finding)
            self.research_findings.append(finding)
        
        self.write_to_notepad(f"Research completed on {len(topics)} topics", "research")
        
        self.after_task()
        return research_results
    
    def create_srs_document(self) -> Dict[str, Any]:
        """Create the SRS document following IEEE 830 standards."""
        self.before_task()
        
        srs_template = {
            "title": "Software Requirements Specification",
            "version": "1.0",
            "date": self._get_timestamp(),
            "sections": {
                "1_introduction": {
                    "purpose": "",
                    "scope": "",
                    "definitions_acronyms_abbreviations": [],
                    "references": [],
                    "overview": ""
                },
                "2_overall_description": {
                    "product_perspective": "",
                    "product_features": [],
                    "user_classes_characteristics": [],
                    "operating_environment": "",
                    "design_constraints": [],
                    "user_documentation": [],
                    "assumptions_dependencies": []
                },
                "3_system_features": [],
                "4_external_interface_requirements": {
                    "user_interfaces": [],
                    "hardware_interfaces": [],
                    "software_interfaces": [],
                    "communications_interfaces": []
                },
                "5_non_functional_requirements": {
                    "performance": [],
                    "safety": [],
                    "security": [],
                    "software_quality_attributes": []
                },
                "6_appendices": [],
                "7_index": []
            }
        }
        
        # Populate from current requirements
        self._populate_srs_from_requirements(srs_template)
        
        self.srs_document = srs_template
        self.write_to_notepad("SRS document created following IEEE 830 standards", "document")
        self.add_todo("Send to Project Manager for verification", "high", "pending")
        
        self.after_task()
        return srs_template
    
    def _populate_srs_from_requirements(self, srs_template: Dict[str, Any]):
        """Populate SRS template with collected requirements."""
        req = self.current_requirements
        
        # Map requirements to SRS sections
        if "introduction" in req:
            srs_template["sections"]["1_introduction"]["purpose"] = req["introduction"].get("purpose", "")
            srs_template["sections"]["1_introduction"]["scope"] = req["introduction"].get("scope", "")
        
        if "overall_description" in req:
            srs_template["sections"]["2_overall_description"]["product_perspective"] = \
                req["overall_description"].get("product_perspective", "")
        
        if "system_features" in req:
            srs_template["sections"]["3_system_features"] = req["system_features"]
        
        if "user_characteristics" in req:
            srs_template["sections"]["2_overall_description"]["user_classes_characteristics"] = \
                req["user_characteristics"]
        
        if "constraints" in req:
            srs_template["sections"]["2_overall_description"]["design_constraints"] = req["constraints"]
        
        if "assumptions" in req:
            srs_template["sections"]["2_overall_description"]["assumptions_dependencies"] = req["assumptions"]
    
    def request_pm_verification(self) -> Tuple[bool, str]:
        """Request Project Manager to verify SRS implementability."""
        self.before_task()
        
        # This would typically call the Project Manager Agent
        # Simulating verification response
        verification_result = True
        feedback = "SRS document verified. Requirements are clear and implementable."
        
        if not verification_result:
            self.append_problem(
                problem="SRS verification failed",
                mistake="Requirements may be unclear or unimplementable",
                reason=feedback
            )
            self.add_todo("Revise SRS document based on PM feedback", "high", "pending")
        else:
            self.write_to_notepad("PM verification successful", "verification")
        
        self.after_task()
        return verification_result, feedback
    
    def finalize_srs(self) -> Dict[str, Any]:
        """Finalize the SRS document after all verifications."""
        self.before_task()
        
        self.write_to_notepad("SRS document finalized and ready for user approval", "finalization")
        
        self.after_task()
        return self.srs_document
    
    def get_clarification_questions_for_user(self) -> List[str]:
        """Get clarification questions to send to user via Chat Agent."""
        return self.clarification_questions
    
    def execute_task(self, **kwargs) -> Any:
        """Execute SRS agent task."""
        task_type = kwargs.get("task_type", "analyze")
        
        if task_type == "receive":
            return self.receive_requirements(kwargs.get("requirements", {}))
        elif task_type == "analyze":
            return self.analyze_requirements()
        elif task_type == "create_document":
            return self.create_srs_document()
        elif task_type == "verify":
            return self.request_pm_verification()
        elif task_type == "finalize":
            return self.finalize_srs()
        else:
            return "Unknown task type"
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

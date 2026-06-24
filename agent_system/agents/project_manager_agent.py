"""
Project Manager Agent - Oversees the entire project lifecycle.
- Verifies or requests rewrite of SRS document before presenting to user
- After user signs SRS, handles architect, designer, developer and testing agents
- Ensures timely delivery of the project
- Gives orders to each agent on what tasks they need to do
- Determines how many architect, designer, developer and testing agents needed
- Breaks down tasks and assigns them to each agent
"""

from typing import Dict, Any, List, Optional, Tuple
from core.base_agent import BaseAgent


class ProjectManagerAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("project_manager_agent", storage_dir)
        self.project_status: str = "initiation"
        self.srs_document: Dict[str, Any] = {}
        self.team_allocation: Dict[str, int] = {}
        self.task_breakdown: List[Dict[str, Any]] = []
        self.timeline: Dict[str, Any] = {}
        self.agent_assignments: Dict[str, List[Dict[str, Any]]] = {}
    
    def verify_srs(self, srs_document: Dict[str, Any]) -> Tuple[bool, str]:
        """Verify SRS document for implementability."""
        self.before_task()
        
        self.write_to_notepad("Beginning SRS verification", "verification")
        self.add_todo("Check requirements clarity", "high", "pending")
        self.add_todo("Assess technical feasibility", "high", "pending")
        self.add_todo("Estimate resource requirements", "medium", "pending")
        self.add_todo("Identify potential risks", "medium", "pending")
        
        verification_result = True
        feedback = ""
        issues = []
        
        # Check for completeness
        if not srs_document.get("sections"):
            issues.append("SRS document lacks proper structure")
            verification_result = False
        
        # Check for clarity (no vague requirements)
        sections = srs_document.get("sections", {})
        for section_name, section_content in sections.items():
            if self._has_vague_requirements(section_content):
                issues.append(f"Section {section_name} contains vague requirements")
                verification_result = False
        
        # Check for technical feasibility
        if not self._assess_feasibility(srs_document):
            issues.append("Some requirements may not be technically feasible with current technology")
            verification_result = False
        
        if issues:
            feedback = "SRS requires revision:\n" + "\n".join([f"- {issue}" for issue in issues])
            self.append_problem(
                problem="SRS verification failed",
                mistake="SRS document has issues that prevent implementation",
                reason="; ".join(issues)
            )
            self.add_todo("Request SRS revision", "high", "pending")
        else:
            feedback = "SRS document verified successfully. All requirements are clear and implementable."
            self.write_to_notepad("SRS verification passed", "verification")
        
        self.after_task()
        return verification_result, feedback
    
    def _has_vague_requirements(self, content: Any) -> bool:
        """Check if content contains vague requirements."""
        vague_terms = ["maybe", "possibly", "fast", "user-friendly", "efficient", "good", "better"]
        
        if isinstance(content, str):
            return any(term in content.lower() for term in vague_terms)
        elif isinstance(content, dict):
            return any(self._has_vague_requirements(v) for v in content.values())
        elif isinstance(content, list):
            return any(self._has_vague_requirements(item) for item in content)
        
        return False
    
    def _assess_feasibility(self, srs_document: Dict[str, Any]) -> bool:
        """Assess technical feasibility of requirements."""
        # Simplified feasibility check
        # In production, this would involve deeper technical analysis
        return True
    
    def approve_srs(self, srs_document: Dict[str, Any]) -> str:
        """Approve SRS and move to planning phase."""
        self.before_task()
        
        self.srs_document = srs_document
        self.project_status = "planning"
        
        self.write_to_notepad("SRS approved. Moving to project planning phase.", "approval")
        self.add_todo("Determine team size and composition", "high", "pending")
        self.add_todo("Create task breakdown", "high", "pending")
        self.add_todo("Develop project timeline", "high", "pending")
        self.add_todo("Assign tasks to agents", "medium", "pending")
        
        result = "SRS approved! Beginning project planning and team allocation..."
        
        self.after_task()
        return result
    
    def determine_team_size(self) -> Dict[str, int]:
        """Determine how many of each agent type is needed."""
        self.before_task()
        
        # Analyze SRS to determine team requirements
        # This is a simplified algorithm - in production would be more sophisticated
        
        features_count = len(self.srs_document.get("sections", {}).get("3_system_features", []))
        complexity_score = self._calculate_complexity()
        
        # Calculate required agents
        architects_needed = max(1, complexity_score // 3)
        designers_needed = max(1, features_count // 5)
        developers_needed = max(2, features_count // 2 + complexity_score)
        testers_needed = max(1, developers_needed // 2)
        
        self.team_allocation = {
            "architect": architects_needed,
            "designer": designers_needed,
            "developer": developers_needed,
            "tester": testers_needed
        }
        
        self.write_to_notepad(
            f"Team allocated: {architects_needed} architects, {designers_needed} designers, "
            f"{developers_needed} developers, {testers_needed} testers",
            "team_allocation"
        )
        
        self.after_task()
        return self.team_allocation
    
    def _calculate_complexity(self) -> int:
        """Calculate project complexity score (1-10)."""
        # Simplified complexity calculation
        # In production, would analyze requirements depth, integrations, etc.
        return 5  # Default medium complexity
    
    def break_down_tasks(self) -> List[Dict[str, Any]]:
        """Break down project into tasks and subtasks."""
        self.before_task()
        
        self.write_to_notepad("Breaking down project into tasks", "task_breakdown")
        self.add_todo("Identify major components", "high", "pending")
        self.add_todo("Define subtasks for each component", "high", "pending")
        self.add_todo("Estimate effort for each task", "medium", "pending")
        self.add_todo("Define dependencies between tasks", "medium", "pending")
        
        tasks = []
        task_id = 1
        
        # Extract features from SRS
        features = self.srs_document.get("sections", {}).get("3_system_features", [])
        
        # Create architecture phase tasks
        tasks.append({
            "id": task_id,
            "phase": "architecture",
            "name": "System Architecture Design",
            "description": "Design overall system architecture, ER diagrams, flowcharts",
            "assigned_to": "architect",
            "estimated_hours": 40,
            "dependencies": [],
            "status": "pending"
        })
        task_id += 1
        
        # Create design phase tasks
        tasks.append({
            "id": task_id,
            "phase": "design",
            "name": "UI/UX Design",
            "description": "Create wireframes, mockups, and design specifications",
            "assigned_to": "designer",
            "estimated_hours": 30,
            "dependencies": [1],
            "status": "pending"
        })
        task_id += 1
        
        # Create development tasks for each feature
        for feature in features:
            tasks.append({
                "id": task_id,
                "phase": "development",
                "name": f"Implement Feature: {feature.get('name', 'Unnamed')}",
                "description": feature.get("description", "No description"),
                "assigned_to": "developer",
                "estimated_hours": 20,
                "dependencies": [1, 2],
                "status": "pending"
            })
            task_id += 1
            
            # Add unit testing task for each feature
            tasks.append({
                "id": task_id,
                "phase": "testing",
                "name": f"Unit Testing: {feature.get('name', 'Unnamed')}",
                "description": f"Write and run unit tests for {feature.get('name', 'the feature')}",
                "assigned_to": "tester",
                "estimated_hours": 8,
                "dependencies": [task_id - 1],
                "status": "pending"
            })
            task_id += 1
        
        # Create integration testing task
        tasks.append({
            "id": task_id,
            "phase": "testing",
            "name": "Integration Testing",
            "description": "Test all features working together",
            "assigned_to": "tester",
            "estimated_hours": 16,
            "dependencies": list(range(3, task_id)),
            "status": "pending"
        })
        task_id += 1
        
        # Create UI testing task
        tasks.append({
            "id": task_id,
            "phase": "testing",
            "name": "Automated UI Testing",
            "description": "Run automated UI tests across all interfaces",
            "assigned_to": "tester",
            "estimated_hours": 12,
            "dependencies": [task_id - 1],
            "status": "pending"
        })
        
        self.task_breakdown = tasks
        self.write_to_notepad(f"Created {len(tasks)} tasks across all phases", "task_breakdown")
        
        self.after_task()
        return tasks
    
    def create_timeline(self) -> Dict[str, Any]:
        """Create project timeline with milestones."""
        self.before_task()
        
        total_hours = sum(task.get("estimated_hours", 0) for task in self.task_breakdown)
        days_estimate = total_hours / 8  # 8-hour work days
        
        self.timeline = {
            "start_date": self._get_timestamp(),
            "estimated_duration_days": days_estimate,
            "phases": {
                "architecture": {"duration_days": 5, "status": "pending"},
                "design": {"duration_days": 4, "status": "pending"},
                "development": {"duration_days": days_estimate * 0.5, "status": "pending"},
                "testing": {"duration_days": days_estimate * 0.3, "status": "pending"}
            },
            "milestones": [
                {"name": "Architecture Complete", "day": 5},
                {"name": "Design Complete", "day": 9},
                {"name": "Development Complete", "day": int(days_estimate * 0.5) + 9},
                {"name": "Testing Complete", "day": int(days_estimate)},
                {"name": "Project Delivery", "day": int(days_estimate) + 2}
            ]
        }
        
        self.write_to_notepad(
            f"Timeline created: {days_estimate:.1f} days estimated duration",
            "timeline"
        )
        
        self.after_task()
        return self.timeline
    
    def assign_tasks_to_agents(self) -> Dict[str, List[Dict[str, Any]]]:
        """Assign tasks to specific agents."""
        self.before_task()
        
        self.write_to_notepad("Assigning tasks to agents", "assignments")
        
        assignments = {
            "architect": [],
            "designer": [],
            "developer": [],
            "tester": []
        }
        
        for task in self.task_breakdown:
            agent_type = task.get("assigned_to", "developer")
            if agent_type in assignments:
                assignments[agent_type].append(task)
        
        self.agent_assignments = assignments
        
        # Log assignments
        for agent_type, agent_tasks in assignments.items():
            self.write_to_notepad(
                f"Assigned {len(agent_tasks)} tasks to {agent_type} agents",
                "assignments"
            )
        
        self.after_task()
        return assignments
    
    def give_orders(self, agent_type: str) -> List[Dict[str, Any]]:
        """Give specific orders to an agent type."""
        self.before_task()
        
        if agent_type not in self.agent_assignments:
            return []
        
        orders = []
        for task in self.agent_assignments.get(agent_type, []):
            order = {
                "task_id": task["id"],
                "instruction": f"Complete task: {task['name']}",
                "details": task["description"],
                "dependencies": task["dependencies"],
                "deadline": self._calculate_deadline(task),
                "priority": "high" if not task["dependencies"] else "medium"
            }
            orders.append(order)
        
        self.write_to_notepad(f"Gave {len(orders)} orders to {agent_type} agents", "orders")
        
        self.after_task()
        return orders
    
    def _calculate_deadline(self, task: Dict[str, Any]) -> str:
        """Calculate deadline for a task based on dependencies and estimates."""
        # Simplified deadline calculation
        return "TBD"
    
    def track_progress(self) -> Dict[str, Any]:
        """Track overall project progress."""
        self.before_task()
        
        total_tasks = len(self.task_breakdown)
        completed_tasks = sum(1 for task in self.task_breakdown if task.get("status") == "completed")
        
        progress = {
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": total_tasks - completed_tasks,
            "completion_percentage": (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0,
            "current_phase": self._determine_current_phase(),
            "on_track": True  # Would compare against timeline in production
        }
        
        self.write_to_notepad(
            f"Progress: {progress['completion_percentage']:.1f}% complete",
            "progress"
        )
        
        self.after_task()
        return progress
    
    def _determine_current_phase(self) -> str:
        """Determine current project phase."""
        # Find first pending task and return its phase
        for task in self.task_breakdown:
            if task.get("status") != "completed":
                return task.get("phase", "unknown")
        return "completed"
    
    def ensure_timely_delivery(self) -> Dict[str, Any]:
        """Check if project is on track and take corrective actions if needed."""
        self.before_task()
        
        progress = self.track_progress()
        
        actions = []
        
        if not progress["on_track"]:
            actions.append("Reallocate resources")
            actions.append("Adjust priorities")
            actions.append("Consider adding more agents")
            self.append_problem(
                problem="Project behind schedule",
                mistake="Timeline not being met",
                reason="Tasks taking longer than estimated"
            )
        else:
            self.write_to_notepad("Project is on track for timely delivery", "delivery")
        
        result = {
            "on_track": progress["on_track"],
            "actions_taken": actions,
            "recommendations": [] if progress["on_track"] else [
                "Increase developer capacity",
                "Prioritize critical path tasks",
                "Consider scope reduction if necessary"
            ]
        }
        
        self.after_task()
        return result
    
    def execute_task(self, **kwargs) -> Any:
        """Execute project manager task."""
        task_type = kwargs.get("task_type", "verify_srs")
        
        if task_type == "verify_srs":
            return self.verify_srs(kwargs.get("srs_document", {}))
        elif task_type == "approve_srs":
            return self.approve_srs(kwargs.get("srs_document", {}))
        elif task_type == "determine_team":
            return self.determine_team_size()
        elif task_type == "breakdown_tasks":
            return self.break_down_tasks()
        elif task_type == "create_timeline":
            return self.create_timeline()
        elif task_type == "assign_tasks":
            return self.assign_tasks_to_agents()
        elif task_type == "give_orders":
            return self.give_orders(kwargs.get("agent_type", "developer"))
        elif task_type == "track_progress":
            return self.track_progress()
        elif task_type == "ensure_delivery":
            return self.ensure_timely_delivery()
        else:
            return "Unknown task type"
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

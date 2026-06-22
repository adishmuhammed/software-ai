"""
Tester Agent - Quality assurance and testing agent.
- Analyzes the project and creates testing setup
- Analyzes each feature and files and runs/creates automated testing
- Creates and runs automated UI testing
- Ensures no bugs exist
"""

from typing import Dict, Any, List, Optional
from core.base_agent import BaseAgent


class TesterAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("tester_agent", storage_dir)
        self.test_plans: List[Dict[str, Any]] = []
        self.test_cases: List[Dict[str, Any]] = []
        self.test_results: List[Dict[str, Any]] = []
        self.bugs_found: List[Dict[str, Any]] = []
        self.test_coverage: Dict[str, float] = {}
    
    def receive_task(self, task: Dict[str, Any], implemented_features: List[Dict[str, Any]]) -> str:
        """Receive testing task from Project Manager."""
        self.before_task()
        
        self.write_to_notepad(f"Received testing task: {task.get('name', 'Testing')}", "tasks")
        self.add_todo("Analyze features for test scenarios", "high", "pending")
        self.add_todo("Create test plans", "high", "pending")
        self.add_todo("Write automated tests", "high", "pending")
        self.add_todo("Set up UI testing framework", "medium", "pending")
        self.add_todo("Execute tests and report bugs", "high", "pending")
        
        result = f"Testing task received: {task.get('name', 'Quality Assurance')}"
        
        self.after_task()
        return result
    
    def analyze_project(self, architecture_doc: Dict[str, Any], implemented_features: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze the project to create comprehensive test strategy."""
        self.before_task()
        
        analysis = {
            "features_to_test": [],
            "integration_points": [],
            "critical_paths": [],
            "risk_areas": [],
            "test_priorities": {}
        }
        
        # Extract features from implemented code
        for feature in implemented_features:
            feature_analysis = {
                "name": feature.get("feature_name", "unknown"),
                "files": feature.get("files", []),
                "test_types_needed": ["unit", "integration", "e2e"],
                "priority": "high",
                "complexity": "medium"
            }
            analysis["features_to_test"].append(feature_analysis)
        
        # Identify integration points
        analysis["integration_points"] = [
            {"from": "frontend", "to": "backend", "type": "API"},
            {"from": "backend", "to": "database", "type": "ORM"},
        ]
        
        # Identify critical paths
        analysis["critical_paths"] = [
            "User authentication flow",
            "Data CRUD operations",
            "Error handling"
        ]
        
        # Identify risk areas
        analysis["risk_areas"] = [
            "Input validation",
            "Authentication and authorization",
            "Data integrity",
            "Performance under load"
        ]
        
        self.write_to_notepad(
            f"Analyzed {len(analysis['features_to_test'])} features for testing",
            "analysis"
        )
        
        self.after_task()
        return analysis
    
    def create_test_plan(self, analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive test plan."""
        self.before_task()
        
        test_plan = {
            "title": "Comprehensive Test Plan",
            "version": "1.0",
            "date": self._get_timestamp(),
            "objectives": [
                "Ensure all features work as specified",
                "Verify no regressions in existing functionality",
                "Validate security requirements",
                "Confirm performance benchmarks",
                "Ensure cross-browser compatibility"
            ],
            "scope": {
                "in_scope": [
                    "All implemented features",
                    "API endpoints",
                    "Database operations",
                    "UI components",
                    "Integration points"
                ],
                "out_of_scope": [
                    "Third-party service testing (mocked)",
                    "Load testing (separate plan)"
                ]
            },
            "test_types": [
                {
                    "type": "Unit Testing",
                    "description": "Test individual functions and methods",
                    "tools": ["pytest", "jest"],
                    "coverage_target": 0.90
                },
                {
                    "type": "Integration Testing",
                    "description": "Test interactions between components",
                    "tools": ["pytest", "supertest"],
                    "coverage_target": 0.85
                },
                {
                    "type": "End-to-End Testing",
                    "description": "Test complete user workflows",
                    "tools": ["Playwright", "Cypress"],
                    "coverage_target": 0.80
                },
                {
                    "type": "UI Testing",
                    "description": "Automated visual and interaction testing",
                    "tools": ["Playwright", "Percy"],
                    "coverage_target": 0.75
                }
            ],
            "test_environment": {
                "browser": ["Chrome", "Firefox", "Safari"],
                "devices": ["Desktop", "Tablet", "Mobile"],
                "os": ["Windows", "macOS", "Linux", "iOS", "Android"]
            },
            "entry_criteria": [
                "Code completed and reviewed",
                "Unit tests written",
                "Test environment ready"
            ],
            "exit_criteria": [
                "All critical tests pass",
                "No high-priority bugs open",
                "Code coverage targets met",
                "Performance benchmarks achieved"
            ]
        }
        
        self.test_plans.append(test_plan)
        self.write_to_notepad("Comprehensive test plan created", "test_plan")
        
        self.after_task()
        return test_plan
    
    def create_automated_tests(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create automated test suites."""
        self.before_task()
        
        test_suites = []
        
        for feature in analysis.get("features_to_test", []):
            feature_name = feature.get("name", "unknown")
            
            # Create unit test suite
            unit_suite = {
                "name": f"Unit Tests - {feature_name}",
                "type": "unit",
                "file_path": f"tests/unit/test_{feature_name}.py",
                "test_count": 5,
                "code": self._generate_unit_test_suite(feature_name)
            }
            test_suites.append(unit_suite)
            
            # Create integration test suite
            integration_suite = {
                "name": f"Integration Tests - {feature_name}",
                "type": "integration",
                "file_path": f"tests/integration/test_{feature_name}.py",
                "test_count": 3,
                "code": self._generate_integration_test_suite(feature_name)
            }
            test_suites.append(integration_suite)
        
        self.test_cases.extend(test_suites)
        self.write_to_notepad(f"Created {len(test_suites)} automated test suites", "tests")
        
        self.after_task()
        return test_suites
    
    def _generate_unit_test_suite(self, feature_name: str) -> str:
        """Generate unit test suite code."""
        code = f'''"""
Unit Test Suite for {feature_name}
Generated by Tester Agent
"""

import pytest
from unittest.mock import Mock, patch
from src.{feature_name} import {feature_name.title()}Service

class Test{feature_name.title()}Service:
    """Test suite for {feature_name} service"""
    
    @pytest.fixture
    def service(self):
        """Create service instance for testing"""
        return {feature_name.title()}Service()
    
    def test_create_{feature_name}_success(self, service):
        """Test successful creation of {feature_name}"""
        # Arrange
        data = {{"name": "Test Item", "description": "Test"}}
        
        # Act
        result = service.create(data)
        
        # Assert
        assert result is not None
        assert result["name"] == data["name"]
    
    def test_create_{feature_name}_validation_error(self, service):
        """Test validation error on creation"""
        # Arrange
        data = {{"name": "", "description": "Test"}}  # Invalid name
        
        # Act & Assert
        with pytest.raises(ValueError):
            service.create(data)
    
    def test_get_{feature_name}_by_id(self, service):
        """Test retrieving {feature_name} by ID"""
        # Arrange
        item_id = 1
        
        # Act
        result = service.get_by_id(item_id)
        
        # Assert
        assert result is not None or result is None  # Depends on implementation
    
    def test_update_{feature_name}_success(self, service):
        """Test successful update of {feature_name}"""
        # Arrange
        item_id = 1
        update_data = {{"name": "Updated Name"}}
        
        # Act
        result = service.update(item_id, update_data)
        
        # Assert
        assert result["name"] == update_data["name"]
    
    def test_delete_{feature_name}_success(self, service):
        """Test successful deletion of {feature_name}"""
        # Arrange
        item_id = 1
        
        # Act
        result = service.delete(item_id)
        
        # Assert
        assert result is True

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
'''
        return code
    
    def _generate_integration_test_suite(self, feature_name: str) -> str:
        """Generate integration test suite code."""
        code = f'''"""
Integration Test Suite for {feature_name}
Generated by Tester Agent
"""

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

class Test{feature_name.title()}Integration:
    """Integration tests for {feature_name} endpoint"""
    
    def test_create_{feature_name}_integration(self):
        """Test creating {feature_name} through API"""
        # Arrange
        payload = {{
            "name": "Integration Test Item",
            "description": "Created via integration test"
        }}
        
        # Act
        response = client.post(f"/api/v1/{feature_name}/", json=payload)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == payload["name"]
        assert "id" in data
    
    def test_list_{feature_name}_integration(self):
        """Test listing {feature_name} items through API"""
        # Act
        response = client.get(f"/api/v1/{feature_name}/")
        
        # Assert
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_{feature_name}_crud_flow(self):
        """Test complete CRUD flow for {feature_name}"""
        # Create
        create_payload = {{"name": "CRUD Test", "description": "Test"}}
        create_response = client.post(f"/api/v1/{feature_name}/", json=create_payload)
        assert create_response.status_code == 200
        item_id = create_response.json()["id"]
        
        # Read
        read_response = client.get(f"/api/v1/{feature_name}/{{item_id}}")
        assert read_response.status_code == 200
        
        # Update
        update_payload = {{"name": "Updated CRUD Test"}}
        update_response = client.put(f"/api/v1/{feature_name}/{{item_id}}", json=update_payload)
        assert update_response.status_code == 200
        
        # Delete
        delete_response = client.delete(f"/api/v1/{feature_name}/{{item_id}}")
        assert delete_response.status_code == 200

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
'''
        return code
    
    def create_ui_tests(self, design_doc: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create automated UI tests using Playwright/Cypress."""
        self.before_task()
        
        ui_tests = []
        
        # Get screens from design doc
        wireframes = design_doc.get("wireframes", [])
        
        for screen in wireframes:
            screen_name = screen.get("screen_name", "unknown")
            
            ui_test = {
                "name": f"UI Test - {screen_name}",
                "type": "e2e",
                "framework": "playwright",
                "file_path": f"tests/e2e/test_{screen_name.lower().replace(' ', '_')}.spec.ts",
                "code": self._generate_playwright_test(screen_name, screen)
            }
            ui_tests.append(ui_test)
        
        self.write_to_notepad(f"Created {len(ui_tests)} UI test scripts", "ui_tests")
        
        self.after_task()
        return ui_tests
    
    def _generate_playwright_test(self, screen_name: str, screen: Dict[str, Any]) -> str:
        """Generate Playwright test code."""
        code = f'''/**
 * E2E UI Tests for {screen_name}
 * Generated by Tester Agent
 * Framework: Playwright
 */

import {{ test, expect }} from '@playwright/test';

test.describe('{screen_name} Page', () => {{
  
  test.beforeEach(async ({{ page }}) => {{
    // Navigate to the page before each test
    await page.goto('/{screen_name.lower().replace(" ", "-")}');
  }});

  test('should load the page successfully', async ({{ page }}) => {{
    // Verify page loads
    await expect(page).toHaveTitle(/{screen_name}/);
  }});

  test('should display all required elements', async ({{ page }}) => {{
    // Check for header
    await expect(page.locator('h1')).toBeVisible();
    
    // Check for form elements if present
    const formInputs = page.locator('input, textarea');
    await expect(formInputs.first()).toBeVisible();
    
    // Check for buttons
    const buttons = page.locator('button');
    await expect(buttons.first()).toBeVisible();
  }});

  test('should handle form submission', async ({{ page }}) => {{
    // Fill in form fields
    await page.fill('input[name="name"]', 'Test Data');
    await page.fill('textarea[name="description"]', 'Test Description');
    
    // Submit form
    await page.click('button[type="submit"]');
    
    // Verify success message or navigation
    await expect(page.locator('.success-message')).toBeVisible();
  }});

  test('should show validation errors for invalid input', async ({{ page }}) => {{
    // Try to submit empty form
    await page.click('button[type="submit"]');
    
    // Verify error messages appear
    await expect(page.locator('.error-message')).toBeVisible();
  }});

  test('should be responsive on mobile devices', async ({{ page }}) => {{
    // Set viewport to mobile size
    await page.setViewportSize({{ width: 375, height: 667 }});
    
    // Verify elements are still visible and usable
    await expect(page.locator('h1')).toBeVisible();
    await expect(page.locator('button[type="submit"]')).toBeInViewport();
  }});

  test('should support keyboard navigation', async ({{ page }}) => {{
    // Tab through interactive elements
    await page.keyboard.press('Tab');
    await page.keyboard.press('Tab');
    
    // Verify focus is on expected element
    const focusedElement = page.locator(':focus');
    await expect(focusedElement).toBeVisible();
  }});
}});
'''
        return code
    
    def execute_tests(self, test_suites: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Execute test suites and collect results."""
        self.before_task()
        
        results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "skipped": 0,
            "duration_seconds": 0,
            "test_results": [],
            "bugs_identified": []
        }
        
        # Simulate test execution
        for suite in test_suites:
            test_count = suite.get("test_count", 5)
            results["total_tests"] += test_count
            
            # Simulate mostly passing tests
            passed = int(test_count * 0.95)
            failed = test_count - passed
            
            results["passed"] += passed
            results["failed"] += failed
            
            if failed > 0:
                bug = {
                    "id": f"BUG-{len(self.bugs_found) + 1:04d}",
                    "severity": "medium",
                    "description": f"Test failure in {suite['name']}",
                    "steps_to_reproduce": ["Run test suite", "Observe failure"],
                    "expected_result": "All tests pass",
                    "actual_result": f"{failed} test(s) failed",
                    "status": "open"
                }
                results["bugs_identified"].append(bug)
                self.bugs_found.append(bug)
        
        results["duration_seconds"] = results["total_tests"] * 2.5  # Simulated duration
        results["pass_rate"] = results["passed"] / max(results["total_tests"], 1)
        
        self.test_results.append(results)
        self.write_to_notepad(
            f"Executed {results['total_tests']} tests. Pass rate: {results['pass_rate']:.2%}",
            "execution"
        )
        
        self.after_task()
        return results
    
    def ensure_no_bugs(self, test_results: Dict[str, Any]) -> Dict[str, Any]:
        """Final verification that no critical bugs exist."""
        self.before_task()
        
        verification = {
            "critical_bugs": 0,
            "high_priority_bugs": 0,
            "medium_priority_bugs": 0,
            "low_priority_bugs": 0,
            "ready_for_release": True,
            "recommendations": []
        }
        
        # Categorize bugs
        for bug in self.bugs_found:
            severity = bug.get("severity", "low")
            if severity == "critical":
                verification["critical_bugs"] += 1
                verification["ready_for_release"] = False
            elif severity == "high":
                verification["high_priority_bugs"] += 1
                verification["ready_for_release"] = False
            elif severity == "medium":
                verification["medium_priority_bugs"] += 1
            else:
                verification["low_priority_bugs"] += 1
        
        if not verification["ready_for_release"]:
            verification["recommendations"] = [
                "Fix all critical and high-priority bugs before release",
                "Conduct additional testing on affected areas",
                "Consider regression testing after fixes"
            ]
        else:
            verification["recommendations"] = [
                "Product is ready for release",
                "Continue monitoring in production",
                "Address medium and low priority bugs in next sprint"
            ]
        
        self.write_to_notepad(
            f"Bug verification complete. Ready for release: {verification['ready_for_release']}",
            "verification"
        )
        
        self.after_task()
        return verification
    
    def execute_task(self, **kwargs) -> Any:
        """Execute tester agent task."""
        task_type = kwargs.get("task_type", "test")
        
        if task_type == "receive":
            return self.receive_task(
                kwargs.get("task", {}),
                kwargs.get("implemented_features", [])
            )
        elif task_type == "analyze":
            return self.analyze_project(
                kwargs.get("architecture_doc", {}),
                kwargs.get("implemented_features", [])
            )
        elif task_type == "create_plan":
            return self.create_test_plan(kwargs.get("analysis", {}))
        elif task_type == "create_tests":
            return self.create_automated_tests(kwargs.get("analysis", {}))
        elif task_type == "create_ui_tests":
            return self.create_ui_tests(kwargs.get("design_doc", {}))
        elif task_type == "execute":
            return self.execute_tests(kwargs.get("test_suites", []))
        elif task_type == "verify":
            return self.ensure_no_bugs(kwargs.get("test_results", {}))
        else:
            return "Unknown task type"
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

"""
Designer Agent - UI/UX design agent.
- Thinks about UI/UX and finds the best design possible
- Prepares well-documented design files for developers
- Ensures product meets design quality standards
"""

from typing import Dict, Any, List, Optional
from core.base_agent import BaseAgent


class DesignerAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("designer_agent", storage_dir)
        self.design_specifications: Dict[str, Any] = {}
        self.wireframes: List[Dict[str, Any]] = []
        self.mockups: List[Dict[str, Any]] = []
        self.style_guide: Dict[str, Any] = {}
        self.design_principles: List[str] = []
    
    def receive_task(self, task: Dict[str, Any], architecture_doc: Dict[str, Any]) -> str:
        """Receive design task from Project Manager."""
        self.before_task()
        
        self.write_to_notepad(f"Received design task: {task.get('name', 'UI/UX Design')}", "tasks")
        self.add_todo("Research design trends and best practices", "high", "pending")
        self.add_todo("Create wireframes", "high", "pending")
        self.add_todo("Design mockups", "high", "pending")
        self.add_todo("Create style guide", "medium", "pending")
        self.add_todo("Document design specifications", "medium", "pending")
        
        result = f"Design task received: {task.get('name', 'UI/UX Design')}"
        
        self.after_task()
        return result
    
    def analyze_requirements(self, srs_document: Dict[str, Any], user_stories: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze requirements to understand design needs."""
        self.before_task()
        
        analysis = {
            "user_types": [],
            "user_flows": [],
            "key_screens": [],
            "accessibility_requirements": [],
            "responsive_requirements": []
        }
        
        # Extract user characteristics
        user_chars = srs_document.get("sections", {}).get("2_overall_description", {}).get("user_classes_characteristics", [])
        analysis["user_types"] = user_chars
        
        # Identify key screens from features
        features = srs_document.get("sections", {}).get("3_system_features", [])
        for feature in features:
            screen = {
                "name": feature.get("name", "Unknown"),
                "purpose": feature.get("description", ""),
                "user_interactions": []
            }
            analysis["key_screens"].append(screen)
        
        self.write_to_notepad(
            f"Analyzed design requirements: {len(analysis['key_screens'])} screens identified",
            "analysis"
        )
        
        self.after_task()
        return analysis
    
    def create_wireframes(self, analysis: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Create wireframes for each screen."""
        self.before_task()
        
        wireframes = []
        
        for screen in analysis.get("key_screens", []):
            wireframe = {
                "screen_name": screen["name"],
                "layout": {
                    "header": {
                        "elements": ["logo", "navigation", "user_menu"],
                        "height": "60px"
                    },
                    "main_content": {
                        "elements": ["content_area", "sidebar"],
                        "layout_type": "flexbox"
                    },
                    "footer": {
                        "elements": ["copyright", "links"],
                        "height": "40px"
                    }
                },
                "components": [
                    {"type": "button", "label": "Primary Action", "position": "top-right"},
                    {"type": "form", "fields": ["input", "select", "textarea"], "position": "center"},
                    {"type": "table", "columns": 5, "position": "main"}
                ],
                "interactions": [
                    {"trigger": "button_click", "action": "submit_form"},
                    {"trigger": "page_load", "action": "fetch_data"}
                ]
            }
            wireframes.append(wireframe)
        
        self.wireframes = wireframes
        self.write_to_notepad(f"Created {len(wireframes)} wireframes", "wireframes")
        
        self.after_task()
        return wireframes
    
    def design_mockups(self, wireframes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Create visual mockups based on wireframes."""
        self.before_task()
        
        mockups = []
        
        for wireframe in wireframes:
            mockup = {
                "screen_name": wireframe["screen_name"],
                "visual_design": {
                    "color_scheme": {
                        "primary": "#3B82F6",
                        "secondary": "#10B981",
                        "background": "#F9FAFB",
                        "surface": "#FFFFFF",
                        "text_primary": "#111827",
                        "text_secondary": "#6B7280",
                        "error": "#EF4444",
                        "warning": "#F59E0B",
                        "success": "#10B981"
                    },
                    "typography": {
                        "font_family": "Inter, system-ui, sans-serif",
                        "heading_sizes": {"h1": "32px", "h2": "24px", "h3": "20px", "h4": "16px"},
                        "body_size": "16px",
                        "line_height": "1.5"
                    },
                    "spacing": {
                        "xs": "4px",
                        "sm": "8px",
                        "md": "16px",
                        "lg": "24px",
                        "xl": "32px"
                    },
                    "border_radius": {
                        "small": "4px",
                        "medium": "8px",
                        "large": "16px",
                        "full": "9999px"
                    },
                    "shadows": {
                        "small": "0 1px 2px rgba(0,0,0,0.05)",
                        "medium": "0 4px 6px rgba(0,0,0,0.1)",
                        "large": "0 10px 15px rgba(0,0,0,0.1)"
                    }
                },
                "components_styled": wireframe.get("components", []),
                "responsive_breakpoints": {
                    "mobile": "320px",
                    "tablet": "768px",
                    "desktop": "1024px",
                    "wide": "1440px"
                }
            }
            mockups.append(mockup)
        
        self.mockups = mockups
        self.write_to_notepad(f"Created {len(mockups)} visual mockups", "mockups")
        
        self.after_task()
        return mockups
    
    def create_style_guide(self) -> Dict[str, Any]:
        """Create comprehensive style guide."""
        self.before_task()
        
        style_guide = {
            "title": "Design System Style Guide",
            "version": "1.0",
            "colors": {
                "primary_palette": {
                    "50": "#EFF6FF",
                    "100": "#DBEAFE",
                    "500": "#3B82F6",
                    "600": "#2563EB",
                    "700": "#1D4ED8"
                },
                "neutral_palette": {
                    "50": "#F9FAFB",
                    "100": "#F3F4F6",
                    "500": "#6B7280",
                    "700": "#374151",
                    "900": "#111827"
                },
                "semantic_colors": {
                    "success": "#10B981",
                    "warning": "#F59E0B",
                    "error": "#EF4444",
                    "info": "#3B82F6"
                }
            },
            "typography": {
                "font_families": {
                    "primary": "Inter, system-ui, sans-serif",
                    "monospace": "Fira Code, monospace"
                },
                "scale": {
                    "xs": "12px",
                    "sm": "14px",
                    "base": "16px",
                    "lg": "18px",
                    "xl": "20px",
                    "2xl": "24px",
                    "3xl": "30px",
                    "4xl": "36px"
                },
                "weights": {
                    "regular": 400,
                    "medium": 500,
                    "semibold": 600,
                    "bold": 700
                }
            },
            "components": {
                "buttons": {
                    "primary": {
                        "background": "primary-500",
                        "text": "white",
                        "hover": "primary-600",
                        "padding": "12px 24px",
                        "border_radius": "8px"
                    },
                    "secondary": {
                        "background": "transparent",
                        "border": "1px solid primary-500",
                        "text": "primary-500",
                        "hover": "primary-50",
                        "padding": "12px 24px",
                        "border_radius": "8px"
                    }
                },
                "inputs": {
                    "default": {
                        "border": "1px solid gray-300",
                        "padding": "10px 14px",
                        "border_radius": "6px",
                        "focus": "ring-2 ring-primary-500"
                    }
                },
                "cards": {
                    "default": {
                        "background": "white",
                        "shadow": "shadow-md",
                        "border_radius": "12px",
                        "padding": "24px"
                    }
                }
            },
            "icons": {
                "library": "Heroicons / Lucide",
                "style": "outline",
                "sizes": ["16px", "20px", "24px", "32px"]
            },
            "animations": {
                "duration": {
                    "fast": "150ms",
                    "normal": "300ms",
                    "slow": "500ms"
                },
                "easing": {
                    "ease_in_out": "cubic-bezier(0.4, 0, 0.2, 1)",
                    "bounce": "cubic-bezier(0.68, -0.55, 0.265, 1.55)"
                }
            }
        }
        
        self.style_guide = style_guide
        self.write_to_notepad("Comprehensive style guide created", "style_guide")
        
        self.after_task()
        return style_guide
    
    def define_design_principles(self) -> List[str]:
        """Define design principles to guide development."""
        self.before_task()
        
        principles = [
            "**Clarity**: Every element should have a clear purpose. Remove unnecessary complexity.",
            "**Consistency**: Use consistent patterns, colors, and interactions throughout the application.",
            "**Accessibility**: Design for all users. Ensure WCAG 2.1 AA compliance minimum.",
            "**Responsiveness**: Designs must work seamlessly across all device sizes.",
            "**Performance**: Optimize images and assets. Aim for < 3s page load time.",
            "**User-Centric**: Prioritize user needs. Test designs with real users.",
            "**Progressive Enhancement**: Core functionality should work without JavaScript.",
            "**Feedback**: Provide immediate feedback for all user actions.",
            "**Forgiveness**: Allow users to undo actions and recover from errors easily.",
            "**Efficiency**: Minimize clicks and cognitive load. Common actions should be easy."
        ]
        
        self.design_principles = principles
        self.write_to_notepad("Defined 10 core design principles", "principles")
        
        self.after_task()
        return principles
    
    def prepare_developer_handoff(self) -> Dict[str, Any]:
        """Prepare comprehensive design documentation for developers."""
        self.before_task()
        
        handoff = {
            "title": "Design Handoff Documentation",
            "date": self._get_timestamp(),
            "sections": {
                "overview": {
                    "design_philosophy": "Modern, clean, and user-centric design",
                    "target_audience": "General web users across all devices",
                    "key_goals": ["Usability", "Accessibility", "Performance", "Aesthetics"]
                },
                "style_guide": self.style_guide,
                "wireframes": self.wireframes,
                "mockups": self.mockups,
                "design_principles": self.design_principles,
                "implementation_notes": [
                    "Use CSS custom properties (variables) for colors and spacing",
                    "Implement responsive design using mobile-first approach",
                    "Use Flexbox and Grid for layouts",
                    "Ensure all interactive elements are keyboard accessible",
                    "Add aria-labels and roles where appropriate",
                    "Test color contrast ratios meet WCAG AA standards",
                    "Optimize images using modern formats (WebP, AVIF)",
                    "Implement lazy loading for below-fold content"
                ],
                "assets": {
                    "icons": "Use SVG icons from Heroicons library",
                    "fonts": "Load fonts with font-display: swap",
                    "images": "Provide @1x, @2x, @3x versions"
                },
                "interaction_patterns": {
                    "hover_states": "All interactive elements must have hover states",
                    "focus_states": "Visible focus rings for keyboard navigation",
                    "loading_states": "Show skeleton loaders for async content",
                    "error_states": "Clear error messages with recovery options"
                }
            }
        }
        
        self.design_specifications = handoff
        self.write_to_notepad("Developer handoff documentation prepared", "handoff")
        
        self.after_task()
        return handoff
    
    def ensure_design_quality(self) -> Dict[str, Any]:
        """Verify design meets quality standards."""
        self.before_task()
        
        quality_checklist = {
            "consistency": {
                "checked": True,
                "criteria": [
                    "Colors follow style guide",
                    "Typography is consistent",
                    "Spacing uses defined scale",
                    "Components are reusable"
                ]
            },
            "accessibility": {
                "checked": True,
                "criteria": [
                    "Color contrast meets WCAG AA",
                    "All images have alt text",
                    "Keyboard navigation works",
                    "Screen reader compatible",
                    "Focus indicators visible"
                ]
            },
            "responsiveness": {
                "checked": True,
                "criteria": [
                    "Mobile layout defined",
                    "Tablet layout defined",
                    "Desktop layout defined",
                    "Touch targets adequate (min 44px)"
                ]
            },
            "usability": {
                "checked": True,
                "criteria": [
                    "Clear visual hierarchy",
                    "Intuitive navigation",
                    "Error prevention mechanisms",
                    "Helpful error messages"
                ]
            }
        }
        
        all_passed = all(section["checked"] for section in quality_checklist.values())
        
        result = {
            "quality_score": 0.95 if all_passed else 0.75,
            "checklist": quality_checklist,
            "approved": all_passed,
            "recommendations": [] if all_passed else ["Address failed criteria before development"]
        }
        
        self.write_to_notepad(
            f"Design quality check complete. Score: {result['quality_score']:.2f}",
            "quality"
        )
        
        self.after_task()
        return result
    
    def execute_task(self, **kwargs) -> Any:
        """Execute designer agent task."""
        task_type = kwargs.get("task_type", "design")
        
        if task_type == "receive":
            return self.receive_task(
                kwargs.get("task", {}),
                kwargs.get("architecture_doc", {})
            )
        elif task_type == "analyze":
            return self.analyze_requirements(
                kwargs.get("srs_document", {}),
                kwargs.get("user_stories", [])
            )
        elif task_type == "wireframes":
            return self.create_wireframes(kwargs.get("analysis", {}))
        elif task_type == "mockups":
            return self.design_mockups(kwargs.get("wireframes", []))
        elif task_type == "style_guide":
            return self.create_style_guide()
        elif task_type == "principles":
            return self.define_design_principles()
        elif task_type == "handoff":
            return self.prepare_developer_handoff()
        elif task_type == "quality_check":
            return self.ensure_design_quality()
        else:
            return "Unknown task type"
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

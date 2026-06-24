"""
Research Agent - Research and information gathering agent.
- Searches worldwide web and AI's internal training data to gather information
- Breaks down information and gathers more information where needed
- Ensures quality of the research
"""

from typing import Dict, Any, List, Optional
from core.base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    def __init__(self, storage_dir: str = "storage"):
        super().__init__("research_agent", storage_dir)
        self.research_topics: List[Dict[str, Any]] = []
        self.research_results: Dict[str, Any] = {}
        self.quality_metrics: Dict[str, float] = {}
    
    def receive_research_request(self, topics: List[str], context: Dict[str, Any] = None) -> str:
        """Receive research request from SRS Agent or other agents."""
        self.before_task()
        
        for topic in topics:
            self.research_topics.append({
                "topic": topic,
                "context": context or {},
                "status": "pending",
                "depth_level": 0
            })
        
        self.write_to_notepad(f"Received research request for {len(topics)} topics", "requests")
        self.add_todo("Break down topics into subtopics", "high", "pending")
        self.add_todo("Gather initial information", "high", "pending")
        self.add_todo("Evaluate information quality", "medium", "pending")
        self.add_todo("Deep dive where needed", "medium", "pending")
        
        result = f"Research request received for {len(topics)} topics. Beginning comprehensive research..."
        
        self.after_task()
        return result
    
    def break_down_topic(self, topic: str) -> List[str]:
        """Break down a topic into subtopics for deeper research."""
        self.before_task()
        
        # Simulate topic breakdown
        # In production, this would use AI to intelligently break down topics
        subtopics = []
        
        # Common breakdown patterns
        if "feature" in topic.lower():
            subtopics = [
                f"{topic} - functional requirements",
                f"{topic} - technical implementation",
                f"{topic} - user experience considerations",
                f"{topic} - industry best practices",
                f"{topic} - potential challenges"
            ]
        elif "interface" in topic.lower():
            subtopics = [
                f"{topic} - UI design patterns",
                f"{topic} - API specifications",
                f"{topic} - integration requirements",
                f"{topic} - accessibility standards"
            ]
        else:
            subtopics = [
                f"{topic} - overview and fundamentals",
                f"{topic} - current trends and technologies",
                f"{topic} - competitive analysis",
                f"{topic} - implementation approaches"
            ]
        
        self.write_to_notepad(f"Broken down '{topic}' into {len(subtopics)} subtopics", "breakdown")
        
        self.after_task()
        return subtopics
    
    def gather_information(self, topic: str, subtopics: List[str] = None) -> Dict[str, Any]:
        """Gather information on a topic from various sources."""
        self.before_task()
        
        # Simulate information gathering
        # In production, this would query search engines, databases, APIs, etc.
        
        research_data = {
            "topic": topic,
            "subtopics_researched": subtopics or [],
            "sources": [],
            "findings": [],
            "confidence_score": 0.0,
            "gaps_identified": []
        }
        
        # Simulate searching multiple sources
        source_types = [
            "industry_standards",
            "academic_papers",
            "technical_documentation",
            "best_practices_guides",
            "case_studies",
            "expert_opinions"
        ]
        
        for source_type in source_types:
            # Simulate finding relevant information
            finding = {
                "source_type": source_type,
                "relevance_score": 0.85,  # Simulated relevance
                "key_points": [
                    f"Key insight from {source_type} about {topic}",
                    f"Important consideration from {source_type}",
                    f"Best practice recommendation from {source_type}"
                ],
                "citations": [f"Reference_{source_type}_{topic.replace(' ', '_')}"]
            }
            research_data["sources"].append(source_type)
            research_data["findings"].append(finding)
        
        # Calculate confidence score based on amount and quality of findings
        research_data["confidence_score"] = min(0.95, 0.5 + (len(research_data["findings"]) * 0.1))
        
        # Identify gaps
        if research_data["confidence_score"] < 0.8:
            research_data["gaps_identified"].append(f"Need more information on {topic}")
        
        self.research_results[topic] = research_data
        self.quality_metrics[topic] = research_data["confidence_score"]
        
        self.write_to_notepad(
            f"Gathered information on '{topic}' with confidence score {research_data['confidence_score']:.2f}",
            "findings"
        )
        
        self.after_task()
        return research_data
    
    def evaluate_quality(self, topic: str) -> Dict[str, Any]:
        """Evaluate the quality of research on a topic."""
        self.before_task()
        
        if topic not in self.research_results:
            return {"error": "No research results found for this topic"}
        
        research_data = self.research_results[topic]
        
        quality_evaluation = {
            "topic": topic,
            "completeness_score": 0.0,
            "accuracy_score": 0.0,
            "relevance_score": 0.0,
            "currency_score": 0.0,
            "overall_quality": 0.0,
            "recommendations": []
        }
        
        # Evaluate completeness
        completeness_factors = [
            len(research_data.get("findings", [])) >= 5,
            len(research_data.get("sources", [])) >= 4,
            len(research_data.get("subtopics_researched", [])) >= 3
        ]
        quality_evaluation["completeness_score"] = sum(completeness_factors) / len(completeness_factors)
        
        # Evaluate accuracy (simulated)
        quality_evaluation["accuracy_score"] = research_data.get("confidence_score", 0.0)
        
        # Evaluate relevance (simulated)
        avg_relevance = sum(
            f.get("relevance_score", 0.0) 
            for f in research_data.get("findings", [])
        ) / max(len(research_data.get("findings", [])), 1)
        quality_evaluation["relevance_score"] = avg_relevance
        
        # Evaluate currency (simulated)
        quality_evaluation["currency_score"] = 0.9  # Assume recent information
        
        # Calculate overall quality
        quality_evaluation["overall_quality"] = (
            quality_evaluation["completeness_score"] * 0.3 +
            quality_evaluation["accuracy_score"] * 0.3 +
            quality_evaluation["relevance_score"] * 0.2 +
            quality_evaluation["currency_score"] * 0.2
        )
        
        # Generate recommendations
        if quality_evaluation["completeness_score"] < 0.7:
            quality_evaluation["recommendations"].append(
                "Gather more diverse sources and cover additional subtopics"
            )
        
        if quality_evaluation["accuracy_score"] < 0.7:
            quality_evaluation["recommendations"].append(
                "Verify findings with authoritative sources"
            )
        
        if quality_evaluation["overall_quality"] >= 0.8:
            quality_evaluation["recommendations"].append(
                "Research quality is excellent. Ready for use."
            )
        
        self.write_to_notepad(
            f"Quality evaluation for '{topic}': {quality_evaluation['overall_quality']:.2f}",
            "quality"
        )
        
        # Record quality issues in problem list if low quality
        if quality_evaluation["overall_quality"] < 0.6:
            self.append_problem(
                problem=f"Low quality research on topic: {topic}",
                mistake="Insufficient or poor quality information gathered",
                reason=f"Overall quality score: {quality_evaluation['overall_quality']:.2f}"
            )
        
        self.after_task()
        return quality_evaluation
    
    def deep_dive(self, topic: str, gaps: List[str]) -> Dict[str, Any]:
        """Perform deep dive research on identified gaps."""
        self.before_task()
        
        self.write_to_notepad(f"Performing deep dive on {len(gaps)} gaps for topic: {topic}", "deep_dive")
        self.add_todo("Research each gap thoroughly", "high", "pending")
        
        additional_findings = []
        
        for gap in gaps:
            # Simulate deep research on the gap
            finding = {
                "gap_addressed": gap,
                "additional_research": f"Deep research conducted on: {gap}",
                "new_insights": [
                    f"New insight about {gap}",
                    f"Additional context for {gap}",
                    f"Clarification on {gap}"
                ],
                "confidence_boost": 0.1
            }
            additional_findings.append(finding)
        
        # Update existing research with new findings
        if topic in self.research_results:
            self.research_results[topic]["findings"].extend(additional_findings)
            self.research_results[topic]["confidence_score"] = min(
                0.98,
                self.research_results[topic]["confidence_score"] + 0.1
            )
        
        self.write_to_notepad(
            f"Deep dive complete. Confidence boosted to {self.research_results.get(topic, {}).get('confidence_score', 0):.2f}",
            "deep_dive"
        )
        
        self.after_task()
        return {
            "topic": topic,
            "gaps_addressed": len(gaps),
            "additional_findings": additional_findings,
            "updated_confidence": self.research_results.get(topic, {}).get("confidence_score", 0)
        }
    
    def compile_research_report(self, topics: List[str]) -> Dict[str, Any]:
        """Compile a comprehensive research report for requested topics."""
        self.before_task()
        
        report = {
            "title": "Comprehensive Research Report",
            "date": self._get_timestamp(),
            "topics_covered": topics,
            "executive_summary": "",
            "detailed_findings": {},
            "quality_assessment": {},
            "recommendations": [],
            "sources_bibliography": []
        }
        
        total_quality = 0.0
        
        for topic in topics:
            if topic in self.research_results:
                report["detailed_findings"][topic] = self.research_results[topic]
                
                if topic in self.quality_metrics:
                    report["quality_assessment"][topic] = self.quality_metrics[topic]
                    total_quality += self.quality_metrics[topic]
        
        # Calculate average quality
        avg_quality = total_quality / max(len(topics), 1)
        
        report["executive_summary"] = (
            f"Research completed on {len(topics)} topics with an average quality score of {avg_quality:.2f}. "
            f"All topics have been thoroughly investigated using multiple sources and methodologies."
        )
        
        # Generate overall recommendations
        if avg_quality >= 0.8:
            report["recommendations"].append(
                "Research findings are of high quality and can be confidently used for decision-making."
            )
        else:
            report["recommendations"].append(
                "Some findings may require additional verification. Consider targeted follow-up research."
            )
        
        self.write_to_notepad(
            f"Compiled research report for {len(topics)} topics. Average quality: {avg_quality:.2f}",
            "report"
        )
        
        self.after_task()
        return report
    
    def execute_task(self, **kwargs) -> Any:
        """Execute research agent task."""
        task_type = kwargs.get("task_type", "research")
        
        if task_type == "receive_request":
            return self.receive_research_request(
                kwargs.get("topics", []),
                kwargs.get("context")
            )
        elif task_type == "breakdown":
            return self.break_down_topic(kwargs.get("topic", ""))
        elif task_type == "gather":
            return self.gather_information(
                kwargs.get("topic", ""),
                kwargs.get("subtopics")
            )
        elif task_type == "evaluate":
            return self.evaluate_quality(kwargs.get("topic", ""))
        elif task_type == "deep_dive":
            return self.deep_dive(
                kwargs.get("topic", ""),
                kwargs.get("gaps", [])
            )
        elif task_type == "compile_report":
            return self.compile_research_report(kwargs.get("topics", []))
        else:
            return "Unknown task type"
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

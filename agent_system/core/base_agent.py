"""
Base Agent class with persistent storage capabilities.
Each agent has:
- notepad: persistent storage for notes (read/write)
- problem_list: persistent storage for problems/mistakes (append only, read for editing tools)
- todo_list: session-based task list (cleaned per session)
"""

import json
import os
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any, Optional


class BaseAgent(ABC):
    def __init__(self, agent_name: str, storage_dir: str = "storage"):
        self.agent_name = agent_name
        self.storage_dir = storage_dir
        self.notepad_path = os.path.join(storage_dir, f"{agent_name}_notepad.json")
        self.problem_list_path = os.path.join(storage_dir, f"{agent_name}_problem_list.json")
        self.todo_list: List[Dict[str, Any]] = []
        
        # Initialize storage files if they don't exist
        self._initialize_storage()
    
    def _initialize_storage(self):
        """Initialize storage files if they don't exist."""
        os.makedirs(self.storage_dir, exist_ok=True)
        
        if not os.path.exists(self.notepad_path):
            self._write_notepad({"notes": [], "last_updated": None})
        
        if not os.path.exists(self.problem_list_path):
            self._write_problem_list({"problems": [], "last_updated": None})
    
    def _read_notepad(self) -> Dict[str, Any]:
        """Read the notepad content."""
        try:
            with open(self.notepad_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"notes": [], "last_updated": None}
    
    def _write_notepad(self, data: Dict[str, Any]):
        """Write to the notepad."""
        data["last_updated"] = datetime.now().isoformat()
        with open(self.notepad_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _read_problem_list(self) -> Dict[str, Any]:
        """Read the problem list content."""
        try:
            with open(self.problem_list_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"problems": [], "last_updated": None}
    
    def _write_problem_list(self, data: Dict[str, Any]):
        """Write to the problem list."""
        data["last_updated"] = datetime.now().isoformat()
        with open(self.problem_list_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def append_problem(self, problem: str, mistake: str, reason: str):
        """Append a problem to the problem list."""
        data = self._read_problem_list()
        problem_entry = {
            "timestamp": datetime.now().isoformat(),
            "problem": problem,
            "mistake": mistake,
            "reason": reason
        }
        data["problems"].append(problem_entry)
        self._write_problem_list(data)
    
    def add_todo(self, task: str, priority: str = "medium", status: str = "pending"):
        """Add a task to the todo list."""
        self.todo_list.append({
            "task": task,
            "priority": priority,
            "status": status,
            "created_at": datetime.now().isoformat()
        })
    
    def update_todo(self, task_index: int, status: str = None, **kwargs):
        """Update a todo item."""
        if 0 <= task_index < len(self.todo_list):
            if status:
                self.todo_list[task_index]["status"] = status
            for key, value in kwargs.items():
                self.todo_list[task_index][key] = value
    
    def clear_todo_list(self):
        """Clear the todo list (called at session end)."""
        self.todo_list = []
    
    def get_todo_list(self) -> List[Dict[str, Any]]:
        """Get the current todo list."""
        return self.todo_list
    
    def read_notepad_first(self):
        """Read notepad before doing any task - must be called by agents."""
        notepad = self._read_notepad()
        return notepad.get("notes", [])
    
    def write_to_notepad(self, note: str, category: str = "general"):
        """Write a note to the notepad."""
        notepad = self._read_notepad()
        note_entry = {
            "timestamp": datetime.now().isoformat(),
            "category": category,
            "note": note
        }
        notepad["notes"].append(note_entry)
        self._write_notepad(notepad)
    
    def shorten_notepad(self, keep_recent: int = 10):
        """Shorten the notepad by keeping only recent notes."""
        notepad = self._read_notepad()
        if len(notepad["notes"]) > keep_recent:
            notepad["notes"] = notepad["notes"][-keep_recent:]
            self._write_notepad(notepad)
    
    @abstractmethod
    def execute_task(self, **kwargs) -> Any:
        """Execute the agent's main task. Must be implemented by subclasses."""
        pass
    
    def before_task(self):
        """Called before executing any task - reads notepad first."""
        self.read_notepad_first()
    
    def after_task(self):
        """Called after completing a task - clears todo list and shortens notepad."""
        self.shorten_notepad()
        self.clear_todo_list()

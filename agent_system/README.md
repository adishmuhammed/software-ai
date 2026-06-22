# Software Building Agent System

A comprehensive multi-agent AI system for automated software development.

## Overview

This system consists of 8 specialized AI agents that work together to transform user requirements into fully tested software:

### Agents

1. **Chat Agent** - User communication interface
   - Primary point of contact for users
   - Gathers requirements through conversation
   - Provides notifications and guidance

2. **SRS Agent** - Requirements analysis
   - Analyzes user requirements
   - Uses Research Agent for unclear sections
   - Creates IEEE 830 compliant SRS documents
   - Ensures no vague statements

3. **Research Agent** - Information gathering
   - Searches for relevant information
   - Breaks down topics for deeper research
   - Ensures research quality

4. **Project Manager Agent** - Project coordination
   - Verifies SRS implementability
   - Determines team size (architects, designers, developers, testers)
   - Breaks down tasks and assigns to agents
   - Ensures timely delivery

5. **Architect Agent** - System design
   - Creates ER diagrams
   - Designs flowcharts
   - Writes user stories and epics
   - Provides developer context instructions

6. **Designer Agent** - UI/UX design
   - Creates wireframes and mockups
   - Develops style guides
   - Ensures design quality and accessibility

7. **Developer Agent** - Code implementation
   - Implements features from specifications
   - Writes syntax-error-free code
   - Creates unit tests for each feature

8. **Tester Agent** - Quality assurance
   - Creates comprehensive test plans
   - Writes automated tests
   - Runs UI testing
   - Ensures bug-free delivery

## Each Agent Has

- **Notepad** - Persistent storage for notes (read/write)
- **Problem List** - Persistent record of mistakes and learnings (append only)
- **Todo List** - Session-based task tracking (cleared per session)

## Project Structure

```
agent_system/
├── core/
│   ├── base_agent.py      # Base agent class with storage
│   └── orchestrator.py    # Coordinates all agents
├── agents/
│   ├── chat_agent.py
│   ├── srs_agent.py
│   ├── research_agent.py
│   ├── project_manager_agent.py
│   ├── architect_agent.py
│   ├── designer_agent.py
│   ├── developer_agent.py
│   └── tester_agent.py
├── ui/
│   ├── app.py             # Flask backend
│   ├── templates/
│   │   └── index.html     # Chat interface
│   └── static/
│       ├── styles.css
│       └── app.js
└── storage/               # Agent persistent storage
```

## Installation

```bash
cd agent_system

# Install dependencies
pip install flask flask-cors

# Run the application
python ui/app.py
```

## Usage

1. Open your browser to `http://localhost:5000`
2. Chat with the AI assistant to describe your project
3. The system will guide you through requirement gathering
4. Click "Run Full Pipeline" to execute all phases automatically

## API Endpoints

- `POST /api/start` - Start new project
- `POST /api/chat` - Send chat message
- `GET /api/status` - Get project status
- `POST /api/requirements` - Submit requirements
- `POST /api/planning` - Execute planning phase
- `POST /api/architecture` - Execute architecture phase
- `POST /api/design` - Execute design phase
- `POST /api/development` - Execute development phase
- `POST /api/testing` - Execute testing phase
- `POST /api/pipeline` - Run complete pipeline

## Features

- ✅ Conversational requirement gathering
- ✅ Automated SRS document generation
- ✅ Intelligent task breakdown
- ✅ Multi-agent collaboration
- ✅ Persistent agent memory
- ✅ Real-time progress tracking
- ✅ Comprehensive testing automation
- ✅ Modern web interface

## License

MIT License

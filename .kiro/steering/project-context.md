---
inclusion: always
---

# AWS Service Decision Engine - Project Context

This is a Python-based decision engine that recommends optimal AWS compute services (Lambda, EC2, ECS) based on workload characteristics.

## Project Structure
- `backend/` - Core Python application
  - `app.py` - Main application entry point
  - `decision_engine.py` - Core decision engine logic
  - `decision_cli.py` - Command-line interface
- `frontend/` - Web interface (HTML)
- `requirements.txt` - Python dependencies

## Key Components
- Multi-factor scoring system (performance, cost, scalability, maintenance, reliability)
- Weighted scoring algorithm with configurable priorities
- Interactive CLI and JSON configuration support
- Extensible architecture for new services/criteria

## Development Guidelines
- Follow Python best practices and PEP 8 style guidelines
- Maintain the scoring-based architecture when adding features
- Ensure backward compatibility for JSON configuration format
- Add comprehensive docstrings for new methods
- Test with various workload scenarios before deployment

## Common Tasks
- Testing: Run with sample configurations to validate scoring
- Adding services: Follow the established pattern in decision_engine.py
- CLI updates: Modify decision_cli.py for new interactive features
- Frontend changes: Update frontend/index.html for web interface
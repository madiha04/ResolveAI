# ResolveAI — AI-Powered IT Support Assistant

An intelligent IT troubleshooting and incident management
application built using Python, Streamlit, Ollama and SQLite.

## Project Overview

ResolveAI aims to simplify IT support operations through
AI-assisted troubleshooting, automated ticket generation
and incident management.

The application combines rule-based troubleshooting with
a locally hosted Large Language Model (LLM) to provide
contextual technical support.

## Features

- AI-powered technical troubleshooting
- Rule-based quick diagnosis
- Context-aware AI conversations
- IT support ticket creation
- Ticket status management
- Incident analytics dashboard
- AI-generated structured ticket information
- Local LLM integration
- Midnight Pro user interface

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | User interface |
| Ollama | Local LLM runtime |
| Llama 3.2 (1B) | AI troubleshooting |
| SQLite | Ticket database |
| SQL | Data management and analytics |
| Git & GitHub | Version control |

## System Architecture

User Input
    |
Streamlit Interface
    |
Troubleshooting Engine / AI Agent
    |
Ollama - Llama 3.2
    |
Ticket Management
    |
SQLite Database
    |
Support Analytics Dashboard

## Project Structure

    ResolveAI/
    ├── app.py
    ├── ai_agent.py
    ├── ticket_agent.py
    ├── troubleshooter.py
    ├── database.py
    ├── styles.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Getting Started

### Prerequisites

- Python
- Ollama
- Git

### Installation

Create a virtual environment:

    python -m venv .venv

Activate the environment on Windows:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

Download the local AI model:

    ollama pull llama3.2:1b

Run the application:

    streamlit run app.py

## Skills Demonstrated

- Python application development
- Generative AI integration
- Prompt engineering
- Local LLM deployment
- SQL and database management
- Workflow automation
- IT incident management
- KPI reporting and analytics
- User interface development
- Version control

## Project Status

Version 0.1 — Work in Progress

### Completed

- Rule-based troubleshooting
- AI-powered diagnosis
- SQLite database integration
- Ticket management
- Ticket analytics
- User interface redesign
- AI-generated ticket information

### Upcoming Improvements

- AI ticket preview and approval
- LLM response time optimization
- Enhanced error handling
- Advanced ticket analytics
- Automated ticket classification
- Application testing
- Cloud deployment evaluation

## Known Limitations

- AI response times depend on local hardware resources.
- Ticket approval functionality is under development.
- AI-generated troubleshooting recommendations require
  human verification.
- The application is a portfolio prototype and is not
  intended for production IT support environments.

## Author

Madeeha Anjum

Computer Science Engineering Graduate

Data Analytics | Python | SQL | Artificial Intelligence

LinkedIn:
https://www.linkedin.com/in/madeeha-anjum-a935b12a7/

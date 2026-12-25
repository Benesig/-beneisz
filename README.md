# AI Story Studio

A local LLM-powered storytelling system designed to automate
short-form content creation through a modular multi-agent workflow.

## Project Overview

AI Story Studio is a personal AI Engineering project that aims
to build an automated video production pipeline using local
AI models and Python.

The current version focuses on story generation, story review,
story editing, and structured JSON validation.

## Project Status

- Current Version: V2.0
- Status: In Development
- Category: AI Engineering / Generative AI
- Architecture: Sequential Multi-Agent Workflow

## Current Features

- Local LLM inference using Ollama
- Thai horror story generation
- Story Writer Agent
- Story Reviewer Agent
- Story Editor Agent
- Structured JSON output
- Centralized data validation
- Modular Python architecture
- Timestamp-based output storage
- GPU-accelerated inference

## System Architecture

```mermaid
flowchart TD
    A[Main Controller] --> B[Story Writer]
    B --> C[Data Validator]
    C --> D[Story Reviewer]
    D --> E[Story Editor]
    E --> F[Data Validator]
    F --> G[Final Story JSON]
```

All three AI roles use the same local Qwen model through
the Ollama API, with different prompts and responsibilities.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Ollama | Local LLM runtime |
| Qwen 2.5 7B | Language model |
| JSON | Structured data exchange |
| Git | Version control |
| GitHub | Source code management |
| FFmpeg | Planned video processing |

## Project Structure

```text
AI-Story-Studio/
├── agents/
│   ├── __init__.py
│   ├── story_agent.py
│   ├── reviewer_agent.py
│   └── editor_agent.py
├── config/
│   ├── __init__.py
│   └── settings.py
├── utils/
│   ├── __init__.py
│   └── validator.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Prerequisites

- Python 3
- Ollama
- Git
- NVIDIA GPU (recommended)

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Download the language model

```powershell
ollama pull qwen2.5:7b
```

### 6. Run the application

Make sure Ollama is running before starting the application.

```powershell
python main.py
```

## Generated Output

Each successful execution creates a timestamped output directory.

```text
outputs/
└── YYYYMMDD_HHMMSS/
    ├── original_story.json
    ├── review.txt
    └── final_story.json
```

## Development Roadmap

- [x] Environment Setup
- [x] Local LLM Integration
- [x] Story Generation
- [x] Story Reviewer Agent
- [x] Story Editor Agent
- [x] JSON Data Validation
- [ ] Story Quality Control
- [ ] Repetition Detection
- [ ] Automatic Retry System
- [ ] Storyboard Generation
- [ ] Character Consistency
- [ ] AI Image Generation
- [ ] Text-to-Speech
- [ ] Subtitle Generation
- [ ] Automated Video Rendering
- [ ] Director Agent
- [ ] Web Dashboard
- [ ] Daily Automation

## Current Limitations

- Generated Thai narration may contain repetitive phrases.
- Story coherence and language quality require improvement.
- The workflow currently follows a predefined sequence.
- Image, audio, and video generation are not yet implemented.

## Learning Objectives

This project is developed through project-based learning,
with a focus on:

- Python Programming
- AI Engineering
- LLM Application Development
- Prompt Engineering
- API Integration
- Multi-Agent Workflow Design
- Software Architecture
- Data Validation
- Debugging
- Version Control

## Development Hardware

- GPU: NVIDIA GeForce RTX 5060 (8 GB VRAM)
- Operating System: Windows 11
- Development Environment: Visual Studio Code

## Project Goal

Build an automated AI video production system capable of
generating one short storytelling video per day using
local AI models.

## Author

Personal AI Engineering Project

## V3 — Automated Story Quality Control

AI Story Studio V3 introduces an automated quality control and self-correction workflow for locally generated stories.

### New Features

- Character-level N-gram analysis
- Automated repetition detection
- Repetition-based quality scoring
- Configurable quality thresholds
- Automatic retry mechanism
- Best candidate selection
- Error recovery during story refinement
- Execution history and quality reports
- Pipeline exit codes
- Automated testing using Pytest and Mocking

### Testing

Run the automated test suite:

```bash
python -m pytest tests/ -v
```

### Current Limitationsฟ

- The quality score measures textual repetition rather than overall storytelling quality.
- Thai narration quality depends on the selected local language model.
- Stories that fail the quality gate require additional review.
- Image, voice, subtitle, and video generation are planned for future versions.

### Development Status

V3 implements the story generation, review, editing, and automated quality control pipeline.

# AI Story Studio

**A Local LLM-Based Multi-Agent Content Generation System**

Version: v0.4.0

## Overview

AI Story Studio is a modular AI-powered content generation system designed to automate the production of short-form storytelling videos using local AI models.

The project combines LLM-based agents, deterministic Python algorithms, structured JSON outputs, automated testing, and human-in-the-loop review.

The long-term goal is to generate complete short-form videos, including narration, images, subtitles, audio, and automated video assembly.

## Current Features

### Story Generation

- Thai horror story generation using Ollama
- Reviewer and Editor agents
- Structured JSON output
- Automated repetition detection
- Quality gates and retry mechanisms
- Best-candidate selection and error recovery

### Visual Planning

- Character Designer Agent
- Visual Bible for characters, props, and locations
- Storyboard Agent
- Scene duration normalization
- Storyboard structural validation
- Entity reference validation
- Automated image prompt construction
- Modular visual pipeline orchestration

### Experimental Features

- Scene-level repetition detection
- Targeted scene revision
- Revision validation and safe data merging
- Repetition regression analysis

Targeted revision is currently experimental and is not integrated into the production retry pipeline.

### Testing

- Unit testing with pytest
- Integration testing with mocked LLM responses
- Real local LLM pipeline testing
- Data integrity verification
- Human-in-the-loop visual correction

Current automated test results: 40/40 passed.

## Technology Stack

- Python
- Ollama
- Qwen2.5:7b
- JSON
- pytest
- Git and GitHub
- FFmpeg — installed for future video assembly

## System Architecture

Story Generation → Review → Editing → Quality Control → Visual Bible → Storyboard → Duration Normalization → Validation → Image Prompts → Human Review

The system separates probabilistic LLM generation from deterministic validation and data processing.

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Install Ollama and download the model using `ollama pull qwen2.5:7b`.
5. Run the application using `python main.py`.

## Running Tests

Run the automated test suite:

`python -m pytest tests/ -v`

## Current Limitations

- Local LLMs may generate repetitive or unnatural Thai narration.
- Repetition scores do not measure overall storytelling quality.
- Storyboard outputs may contain semantic inconsistencies.
- Character and prop references may require manual correction.
- Visual outputs require human review.
- The complete production pipeline has not yet been validated end-to-end.
- Image, voice, subtitle, and video generation are not implemented yet.

## Development Roadmap

- [x] Environment setup
- [x] Story generation
- [x] Reviewer and Editor agents
- [x] Story quality control
- [x] Character design and storyboard planning
- [ ] Local AI image generation with ComfyUI
- [ ] Voice generation
- [ ] Subtitle generation
- [ ] FFmpeg video assembly
- [ ] Director Agent and memory
- [ ] Web dashboard
- [ ] Daily automation

## Project Purpose

This project is developed as a hands-on learning and portfolio project focused on AI engineering, software architecture, Python development, multi-agent workflows, automation, debugging, and automated testing.
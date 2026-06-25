# Agentic Blog Writer

## Overview

Agentic Blog Writer is a multi-phase AI-powered content generation system built using Google's Gemini API. The application follows an agentic workflow where each phase performs a specialized task and passes its output to the next phase, ultimately producing a complete, well-structured blog post.

The system demonstrates how AI agents can collaborate through sequential task execution, transforming a simple topic into a polished article with an introduction, detailed sections, and a conclusion.

---

## Features

* Automated blog outline generation
* Dynamic section writing based on generated outline points
* AI-generated introduction and conclusion
* Multi-phase agent workflow
* Structured blog formatting
* Markdown file export
* Modular and extensible architecture
* Powered by Gemini 2.5 Flash

---

## Workflow

The application consists of three primary phases:

### Phase 1: Outline Generation

Generates a structured three-point outline for a given topic.

**Input**

```text
The Future of Cloud Computing
```

**Output**

```text
[
  "Evolution of Cloud Infrastructure",
  "Business Impact and Applications",
  "Future Trends and Challenges"
]
```

---

### Phase 2: Section Writing

Each outline point is passed to a dedicated content-generation function that produces a detailed section.

**Input**

```text
Evolution of Cloud Infrastructure
```

**Output**

```text
A detailed 150-200 word section covering the topic.
```

---

### Phase 3: Blog Compilation

The generated introduction, sections, and conclusion are combined into a professionally formatted markdown blog post.

**Output Structure**

```text
Title
│
├── Introduction
├── Section 1
├── Section 2
├── Section 3
└── Conclusion
```

---

## Architecture

```text
User Topic
     │
     ▼
Generate Outline
     │
     ▼
Outline Points
     │
     ▼
Write Sections
     │
     ▼
Generated Sections
     │
     ▼
Compile Blog
     │
     ▼
Final Markdown Blog
```

---

## Project Structure

```text
agentic-blog-writer/
│
├── main.py
├── conversation_memory.json
├── blog_output.md
├── requirements.txt
└── README.md
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/agentic-blog-writer.git
cd agentic-blog-writer
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Set up your Google Gemini API credentials before running the project.

Example:

```python
from google import genai

client = genai.Client(api_key="YOUR_API_KEY")
```

Alternatively, store the API key as an environment variable.

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

---

## Usage

Update the topic inside the script:

```python
topic = "The Future of Cloud Computing"
```

Run the application:

```bash
python main.py
```

---

## Sample Output

```text
The Future of Cloud Computing

Introduction

Cloud computing continues to transform how businesses build,
deploy, and scale applications...

1. Evolution of Cloud Infrastructure

Cloud platforms have evolved significantly over the last decade...

2. Business Impact and Applications

Organizations leverage cloud technologies to reduce costs...

3. Future Trends and Challenges

Emerging technologies such as AI and edge computing...

Conclusion

The future of cloud computing promises greater scalability,
automation, and innovation...
```

---

## Technologies Used

* Python
* Google Gemini API
* Gemini 2.5 Flash
* JSON
* Markdown

---

## Learning Objectives

This project demonstrates:

* Agentic AI workflows
* Multi-stage content generation pipelines
* Prompt engineering techniques
* AI orchestration patterns
* Modular software design
* LLM-powered automation

---

## Future Improvements

* Support for variable-length outlines
* Web research integration
* Citation generation
* Multi-agent collaboration
* Blog SEO optimization
* Streamlit web interface
* LangGraph integration
* Persistent memory system

---

## License

This project is open source and available under the MIT License.

---

## Author

Developed as an exploration of Agentic AI systems and automated content generation using Google's Gemini models.

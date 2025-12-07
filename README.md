# Fluxagents Crew

Welcome to the **Fluxagents Crew** project - an AI-powered LinkedIn content creation pipeline built with [crewAI](https://crewai.com). This system uses three specialized AI agents to transform project updates into engaging, optimized LinkedIn posts ready for publication.

## What It Does

Fluxagents automates your LinkedIn content creation workflow:

1. **Input**: Provide project updates, findings, or technical achievements
2. **Processing**: Three AI agents collaborate sequentially to craft the perfect post
3. **Output**: A polished LinkedIn post with optimal scheduling recommendation in `output/report.md`

## The Agent Workflow

### 🖊️ Writer Agent
Transforms your project updates into an engaging first-person LinkedIn post. Focuses on:
- Clear storytelling that makes technical topics accessible
- Authentic tone with compelling hooks
- 150-300 word limit optimized for LinkedIn engagement

### ✨ Curator Agent
Refines the draft to maximize engagement while maintaining authenticity:
- Enhances clarity and readability with strategic formatting
- Adds relevant hashtags (3-5) for discoverability
- Ensures first-person voice with no "we/our" language
- Optimizes for meaningful comments, not just likes

### 📅 Scheduler Agent
Recommends the optimal day and time to publish based on:
- LinkedIn engagement patterns (peak times: Tue-Thu, 8-10 AM or 12-1 PM)
- Content type and target audience (B2B professionals, developers, AI enthusiasts)
- Industry best practices for technical content

## Installation

**Requirements**: Python >=3.10 <3.14

This project uses [UV](https://docs.astral.sh/uv/) for dependency management.

1. Install UV:
```bash
pip install uv
```

2. Install dependencies:
```bash
crewai install
```

3. **Configure API Keys** - Add to `.env` file:
```bash
OPENAI_API_KEY=your_openai_key_here
NEWS_API_KEY=your_newsapi_key_here  # Optional: for AI news integration
```

## Running the Project

Run from the root folder:

```bash
crewai run
```

You'll be prompted to enter your project updates. The crew will then:
1. Generate a draft post (Writer)
2. Refine and optimize it (Curator)
3. Recommend posting time (Scheduler)

**Output**: Check `output/report.md` for your curated LinkedIn post with scheduling recommendation.

## Customization

### Agent Configuration
**`src/fluxagents/config/agents.yaml`** - Configure agent roles, goals, and backstories

### Task Definitions
**`src/fluxagents/config/tasks.yaml`** - Define task descriptions, requirements, and expected outputs

### Crew Logic
**`src/fluxagents/crew.py`** - Modify crew composition, add tools, or change the sequential workflow

### Input Format
**`src/fluxagents/main.py`** - Customize how project updates are collected and passed to agents

### Tools
**`src/fluxagents/tools/find_news.py`** - News Tool fetches latest AI/CrewAI news (optional integration)

## Project Structure

```
fluxagents/
├── src/fluxagents/
│   ├── config/
│   │   ├── agents.yaml      # Agent definitions
│   │   └── tasks.yaml       # Task definitions
│   ├── tools/
│   │   └── find_news.py     # News API integration
│   ├── crew.py              # Crew orchestration
│   └── main.py              # Entry point
├── output/
│   └── report.md            # Generated LinkedIn post
└── README.md
```

## Project Status

**Last Completed**: Enhanced all agent and task configurations (December 2025)
- ✅ Improved task definitions in `tasks.yaml` with specific constraints and quality criteria
- ✅ Enhanced agent definitions in `agents.yaml` with rich backstories and clear goals  
- ✅ Updated README with accurate project description and comprehensive TODO tracking

**Current Goal**: Validate changes in the system with real-world testing and expand functionality

**Next 3 Steps**:
1. **Test the enhanced system** - Run `crewai run` with real project updates and validate output quality
2. **Add example outputs** - Document sample LinkedIn posts in README to showcase capabilities
3. **Create output validation** - Implement automated checks for post quality (word count, first-person language, etc.)

---

## TODO

> **Priority Levels**: P1 (Critical/Next), P2 (Important), P3 (Future Enhancement)

### 🚀 Features
- [ ] **[P1]** Add example LinkedIn posts to README | `README.md`
- [ ] **[P1]** Implement output validation checks (word count, first-person) | `src/fluxagents/crew.py`
- [ ] **[P2]** Add image generation for post visuals | `src/fluxagents/tools/` (new)
- [ ] **[P2]** Implement post preview with LinkedIn formatting | `src/fluxagents/main.py`
- [ ] **[P3]** Multi-platform support (Twitter/X, Medium) | `src/fluxagents/config/`
- [ ] **[P3]** Post scheduling integration (Buffer, Hootsuite, LinkedIn API) | `src/fluxagents/tools/` (new)
- [ ] **[P3]** Build web interface for input/output | New directory `webapp/`

### 🔧 Improvements
- [ ] **[P1]** Add post quality scoring (readability, engagement potential) | `src/fluxagents/tools/` (new)
- [ ] **[P2]** Create post template library (announcement, reflection, discovery) | `src/fluxagents/templates/` (new)
- [ ] **[P2]** Enhance News Tool with context filtering | `src/fluxagents/tools/find_news.py`
- [ ] **[P3]** Implement A/B testing suggestions | `src/fluxagents/crew.py`
- [ ] **[P3]** Add analytics tracking for published posts | `src/fluxagents/tools/` (new)

### 📝 Documentation
- [ ] **[P1]** Document best practices for writing project updates | `README.md` or `docs/`
- [ ] **[P2]** Add troubleshooting guide (common errors, solutions) | `docs/TROUBLESHOOTING.md` (new)
- [ ] **[P2]** Create contribution guidelines | `CONTRIBUTING.md` (new)
- [ ] **[P3]** Create video walkthrough of the workflow | External (YouTube/Loom)

### 🧪 Testing & Quality
- [ ] **[P1]** Create test suite with sample project updates | `tests/` (new)
- [ ] **[P2]** Add unit tests for custom tools | `tests/test_tools.py` (new)
- [ ] **[P2]** Implement integration tests for full crew workflow | `tests/test_integration.py` (new)
- [ ] **[P3]** Add CI/CD pipeline (GitHub Actions) | `.github/workflows/` (new)

---

*Let's create engaging content together with the power of AI and crewAI!*

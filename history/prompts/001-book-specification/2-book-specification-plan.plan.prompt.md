---
id: 2
title: Book Specification Plan
stage: plan
date: 2025-12-07
surface: agent
model: Gemini
feature: 001-book-specification
branch: 001-book-specification
user: {{USER}}
command: /sp.plan
labels: [plan, book-structure]
links:
  spec: specs/001-book-specification/spec.md
  ticket: null
  adr: null
  pr: null
files:
- specs/001-book-specification/plan.md
- specs/001-book-specification/research.md
- specs/001-book-specification/data-model.md
- specs/001-book-specification/contracts/openapi.yaml
- specs/001-book-specification/quickstart.md
- GEMINI.md
tests:
null
---

## Prompt

/sp.plan # Project Plan — Physical AI & Humanoid Robotics Book

## Phase 1 — Setup (Day 1)
- Initialize Docusaurus project
- Connect Spec-Kit Plus
- Create empty chapters folder
- Add /sp files and system

## Phase 2 — Book Writing with Claude Code (Week 1)
- Generate Part 1 (Foundations)
- Generate Part 2 (ROS 2)
- Generate Part 3 (Gazebo + Unity)
- Generate Part 4 (NVIDIA Isaac)
- Generate Part 5 (Humanoids)
- Generate Part 6 (VLA)
- Write Capstone project section

Automation:  
Use Claude Code Subagents for:
- “ROS 2 Writer Agent”
- “Simulation Writer Agent”
- “Isaac Writer Agent”
- “Humanoid Engineering Agent”

## Phase 3 — RAG Chatbot (Week 2)
1. Create FastAPI backend
2. Create data pipeline to embed markdown files
3. Upload vectors to Qdrant Cloud
4. Create Postgres schema for:
   - users
   - personalization settings
5. Add ChatKit UI to Docusaurus
6. Implement “highlighted text only” query mode

## Phase 4 — Better-Auth Integration (Week 3)
- Add signup form with questions:  
  *“Your hardware?”*  
  *“ROS experience?”*  
  *“Have Jetson?”*

- Add user profile page
- Store preferences in Postgres

## Phase 5 — Chapter Personalization (Week 3)
- Add “Personalize this chapter” button  
- Dynamically rewrite text based on stored skill level

## Phase 6 — Urdu Translation System (Week 4)
- Add “Translate to Urdu” toggle per chapter
- Generate Urdu versions automatically

## Phase 7 — Final Deployment
- Push GitHub Repo
- Deploy GitHub Pages
- Create 90-second demo video
- Submit via Google Form

## Success Milestones
- ✔ All book chapters completed
- ✔ RAG chatbot functional
- ✔ Personalization working
- ✔ Urdu toggle functional
- ✔ Repo + deployment + video ready

## Response snapshot

The implementation plan for the book specification has been generated and saved to `specs/001-book-specification/plan.md`. This includes details on technical context, a constitution check, and project structure.

Research into testing frameworks has been documented in `specs/001-book-specification/research.md`.

The data model for the project's entities has been defined in `specs/001-book-specification/data-model.md`.

API contracts for the RAG chatbot, authentication/personalization, and translation services have been generated in `specs/001-book-specification/contracts/openapi.yaml`.

A high-level quickstart guide for setting up the project has been created at `specs/001-book-specification/quickstart.md`.

The agent's context has been updated to reflect new technologies.

## Outcome

- ✅ Impact: Created the implementation plan for the book specification, including research, data model, API contracts, and a quickstart guide.
- 🧪 Tests: No tests were run as part of this planning phase.
- 📁 Files:
  - `specs/001-book-specification/plan.md` (created/modified)
  - `specs/001-book-specification/research.md` (created)
  - `specs/001-book-specification/data-model.md` (created)
  - `specs/001-book-specification/contracts/openapi.yaml` (created)
  - `specs/001-book-specification/quickstart.md` (created)
  - `GEMINI.md` (modified)
- 🔁 Next prompts: The user can now proceed with task generation (`/sp.tasks`).
- 🧠 Reflection: The planning phase was successful in detailing the technical aspects and generating necessary design artifacts.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): N/A.
- Prompt variant (if applicable): N/A.
- Next experiment (smallest change to try): N/A.

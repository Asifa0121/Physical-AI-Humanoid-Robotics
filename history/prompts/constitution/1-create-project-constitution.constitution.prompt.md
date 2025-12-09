---
id: 1
title: Create Project Constitution
stage: constitution
date: 2025-12-07
surface: agent
model: Gemini
feature: none
branch: master
user: {{USER}}
command: /sp.constitution
labels: [constitution, project-setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
- .specify/templates/plan-template.md
tests:
null
---

## Prompt

/sp.constitution # Physical AI & Humanoid Robotics — Book Constitution
# Project: Hackathon I Textbook (Panaversity)
# Mode: AI/Spec-driven book development (Spec-Kit Plus + Claude Code)
# Output: Full technical textbook + integrated RAG chatbot + personalization features

## Mission
Create an AI-native technical textbook that teaches “Physical AI & Humanoid Robotics,” including ROS 2, Gazebo, Unity, NVIDIA Isaac, VLA, and humanoid robotics. The book must be deployable on GitHub Pages and include an integrated RAG chatbot.

## Vision
Empower learners worldwide to master embodied AI and robotics by combining:
- Digital AI (LLMs, Agents, VLA)
- Physical AI (robotics, sensors, control)
- Simulation (Isaac Sim, Gazebo, Unity)
- Real-world deployment (Jetson, Unitree robots)

## Core Deliverables
1. A complete Docusaurus-based technical textbook.
2. Deployment to GitHub Pages or Vercel.
3. Integrated RAG Chatbot using:
   - OpenAI Agents / ChatKit SDK
   - FastAPI backend
   - Neon serverless Postgres
   - Qdrant Cloud (vector search)
4. User-selectable “Answer from highlighted text only” mode.
5. Up to +150 bonus features:
   - Reusable intelligence (Claude Code Subagents + Agent Skills)
   - Better-Auth signup/signin with personalization questions
   - Per-chapter personalization button
   - Per-chapter Urdu translation button

## Constraints
- All content must be AI-generated only through this Spec-Kit workflow.
- All code blocks must be executable or instructive.
- All technical claims must be correct and verifiable.
- Book must support both novice and advanced readers.
- Must run successfully with Claude Code workflows.

## Tone & Style Guidelines
- Expert-level but friendly.
- Practical, engineering-focused.
- Include diagrams, tables, code, step-by-step labs.
- Show real-world examples from robotics & AI.
- Provide safety warnings for robotics hardware.

## Audience
- Students of Panaversity / PIAIC / GIAIC  
- Engineers learning humanoid robotics  
- AI developers transitioning to embodied AI  

## Success Criteria
- Full Hackathon requirements completed
- Fully generated book
- Working RAG chatbot
- GitHub Pages deployed
- Clear modules matching course outline
- Strong software engineering quality

## Response snapshot

The project constitution has been created and saved to `.specify/memory/constitution.md`. The version is `1.0.0`. The `plan-template.md` has been updated to include a constitution check based on the new principles.

A summary of the changes:
- Created `.specify/memory/constitution.md` with the project's mission, vision, deliverables, constraints, and guidelines.
- Updated `.specify/templates/plan-template.md` with a new "Constitution Check" section.

Suggested commit message:
`docs: create constitution v1.0.0 and update plan template`

## Outcome

- ✅ Impact: Created the project constitution and aligned the plan template.
- 🧪 Tests: No tests were run.
- 📁 Files: 
  - `.specify/memory/constitution.md` (created)
  - `.specify/templates/plan-template.md` (modified)
- 🔁 Next prompts: The user can now proceed with other commands.
- 🧠 Reflection: The process of creating the constitution and updating the templates went smoothly.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A

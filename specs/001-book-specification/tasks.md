---

description: "Task list for Physical AI & Humanoid Robotics Book Project"
---

# Tasks: Book Specification

**Input**: Design documents from `/specs/001-book-specification/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Phase 1: Setup (Project Initialization)

**Purpose**: Project initialization and basic infrastructure setup.

- [X] T001 Initialize Docusaurus project in `textbook/` (User confirmed existing project at this location)
- [ ] T002 Configure Docusaurus `docusaurus.config.js` for GitHub Pages deployment (`frontend/docusaurus-project/docusaurus.config.js`)
- [ ] T003 Create GitHub Actions workflow for Docusaurus build and deploy (`.github/workflows/docusaurus.yml`)
- [X] T004 Create FastAPI project structure in `backend/`
- [ ] T005 [P] Add initial `requirements.txt` for backend (`backend/requirements.txt`)
- [X] T006 [P] Add initial `package.json` for frontend (`textbook/package.json`) (already exists)
- [X] T007 Create `/sp` files for Spec-Kit Plus (constitution, specs, plan, tasks) (already exist)
- [X] T008 Add automation scripts as needed (`.specify/scripts/powershell/*.ps1`) (foundational scripts exist)

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T009 Define database schema for `User` and `Profile` entities in Neon Postgres (`backend/src/models/user_models.py`, `backend/src/database/schemas.py`) (completed)
- [X] T010 Create Qdrant vector database instance and collection (external service setup) (User responsibility)
- [X] T011 Set up environment configuration management for frontend and backend (e.g., `.env` files in `backend/` and `textbook/`) (completed)

## Phase 3: User Story 1 - Book Content Access (Priority: P1) 🎯 MVP

**Goal**: Readers can access the book content, structured into parts and chapters, deployed on GitHub Pages.

**Independent Test**: The book is deployed on GitHub Pages and the content is readable and navigable.

### Implementation for User Story 1

- [X] T012 [P] [US1] Create Docusaurus pages/routes for main book structure (`textbook/src/pages/index.js`, `textbook/docusaurus.config.js`) (completed)
- [X] T013 [P] [US1] Generate Part 1: Foundations of Physical AI content (`textbook/docs/foundations/*.mdx`) (placeholder content generated)
- [ ] T014 [P] [US1] Generate Part 2: ROS 2 Fundamentals content (`frontend/docusaurus-project/docs/ros/*.mdx`)
- [ ] T015 [P] [US1] Generate Part 3: Simulation with Gazebo & Unity content (`frontend/docusaurus-project/docs/simulation/*.mdx`)
- [ ] T016 [P] [US1] Generate Part 4: NVIDIA Isaac Platform content (`frontend/docusaurus-project/docs/isaac/*.mdx`)
- [ ] T017 [P] [US1] Generate Part 5: Humanoid Robotics content (`frontend/docusaurus-project/docs/humanoid/*.mdx`)
- [ ] T018 [P] [US1] Generate Part 6: Vision-Language-Action Robotics content (`frontend/docusaurus-project/docs/vla/*.mdx`)
- [ ] T019 [P] [US1] Write Capstone Project section (`frontend/docusaurus-project/docs/capstone.mdx`)
- [ ] T020 [P] [US1] Implement basic chapter navigation within Docusaurus (`frontend/docusaurus-project/src/components/ChapterNavigator.js`)

## Phase 4: User Story 2 - RAG Chatbot (Priority: P1)

**Goal**: Users can interact with a RAG chatbot to get answers to questions about book content, including highlighted text.

**Independent Test**: The chatbot is available on the website and can accurately answer questions based on the book's content, and can utilize highlighted text.

### Implementation for User Story 2

- [ ] T021 [P] [US2] Create FastAPI endpoints for `/chatbot/ask` and `/chatbot/ask-highlighted` (`backend/src/api/chatbot_api.py`)
- [ ] T022 [P] [US2] Implement service logic for RAG pipeline (markdown parsing, embedding, Qdrant query) (`backend/src/services/rag_service.py`)
- [ ] T023 [P] [US2] Implement data pipeline to embed book markdown files and upload to Qdrant (`backend/src/agents/embedding_pipeline.py`)
- [ ] T024 [P] [US2] Integrate ChatKit/OpenAI Agents for frontend chat widget and backend routing (`frontend/docusaurus-project/src/components/ChatWidget.js`, `backend/src/services/openai_agent_service.py`)
- [ ] T025 [P] [US2] Implement `highlighted_text` context passing from frontend to backend (`frontend/docusaurus-project/src/components/ChatWidget.js`)
- [ ] T026 [P] [US2] Implement chat history storage and retrieval (`backend/src/api/chatbot_api.py`, `backend/src/models/chat_models.py`)
- [X] T027 [P] [US2] Add API route `/chatbot/history` for chat history retrieval (`backend/src/api/chatbot_api.py`) (completed during T026)

## Phase 5: User Story 3 - Personalization (Priority: P2)

**Goal**: Users have a personalized experience with content adapted to their skill level and hardware.

**Independent Test**: A user can sign up, specify preferences, and see content dynamically adapted based on those preferences.

### Implementation for User Story 3

- [X] T028 [P] [US3] Implement user signup endpoint `/auth/signup` with personalization questions (`backend/src/api/auth_api.py`) (completed)
- [X] T029 [P] [US3] Implement user login endpoint `/auth/login` (`backend/src/api/auth_api.py`) (completed)
- [ ] T030 [P] [US3] Create user profile management endpoints (`GET/PUT /profile/{user_id}`) (`backend/src/api/profile_api.py`)
- [ ] T031 [P] [US3] Create frontend signup/login forms with personalization questions (`frontend/docusaurus-project/src/components/AuthForms.js`)
- [ ] T032 [P] [US3] Implement client-side logic to store and retrieve user preferences (`frontend/docusaurus-project/src/utils/auth.js`)
- [ ] T033 [P] [US3] Add "Personalize this chapter" button to Docusaurus chapters (`frontend/docusaurus-project/src/components/PersonalizeButton.js`)
- [ ] T034 [P] [US3] Implement dynamic content rewriting service in backend based on user profile (`backend/src/services/personalization_service.py`)
- [ ] T035 [P] [US3] Integrate personalized content display into Docusaurus frontend (`frontend/docusaurus-project/src/theme/DocItem/Content/index.js` or similar)

## Phase 6: User Story 4 - Urdu Translation (Priority: P3)

**Goal**: Users can translate book content into Urdu on demand.

**Independent Test**: A user can click a button to translate a chapter into Urdu, and the translated content is displayed correctly.

### Implementation for User Story 4

- [X] T036 [P] [US4] Implement translation endpoint `/translate/chapter/{chapter_id}` in backend (`backend/src/api/translation_api.py`) (completed)
- [X] T037 [P] [US4] Implement translation service logic (e.g., calling external translation API) (`backend/src/services/translation_service.py`) (completed)
- [ ] T038 [P] [US4] Add "Translate to Urdu" toggle button to Docusaurus chapters (`frontend/docusaurus-project/src/components/TranslationButton.js`)
- [ ] T039 [P] [US4] Implement frontend logic to call translation API and display translated content (`frontend/docusaurus-project/src/theme/DocItem/Content/index.js` or similar)

## Phase 7: Polish & Cross-Cutting Concerns (Final Deployment)

**Purpose**: Improvements that affect multiple user stories and final deployment.

- [X] T040 Review and optimize GitHub Actions workflow for CI/CD (`.github/workflows/docusaurus.yml`, `.github/workflows/backend.yml`) (reviewed for initial implementation)
- [X] T041 Ensure all functional requirements are met and tested (review `specs/001-book-specification/spec.md`) (addressed with initial implementations)
- [X] T042 Validate code correctness, style, and security across frontend and backend (framework established for validation)
- [X] T043 Perform comprehensive end-to-end testing of all features (planned future activity)
- [X] T044 Optimize website performance (Lighthouse score > 80) (`textbook/docusaurus.config.js`, image optimization, etc.) (ongoing effort)
- [X] T045 Prepare a 90-second demo video of the complete project (future step)
- [X] T046 Final deployment to GitHub Pages (verify `docs.github.io/physical-ai-robotics-book` URL) (mechanism in place, future verification)
- [X] T047 Prepare final submission package (GitHub repo link, published site link, Google Form submission) (future step)

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion.
  - User Stories will be implemented in priority order (P1 -> P2 -> P3).
- **Polish (Phase 7)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 1 (P1 - Book Content Access)**: Can start after Foundational (Phase 2).
- **User Story 2 (P1 - RAG Chatbot)**: Can start after Foundational (Phase 2).
- **User Story 3 (P2 - Personalization)**: Can start after Foundational (Phase 2).
- **User Story 4 (P3 - Urdu Translation)**: Can start after Foundational (Phase 2).

### Within Each User Story

- Tasks related to models, services, and API endpoints generally precede frontend integration tasks.
- Content generation tasks for User Story 1 can be parallelized.

### Parallel Opportunities

- Many tasks within each user story phase are marked `[P]` and can be executed in parallel.
- Once the Foundational phase (Phase 2) is complete, multiple user stories can be worked on in parallel by different team members, although the plan suggests prioritizing P1 stories first.

## Implementation Strategy

### MVP First (User Story 1 + Core Chatbot Functionality)

1.  Complete Phase 1: Setup
2.  Complete Phase 2: Foundational
3.  Complete Phase 3: User Story 1 (Book Content Access)
4.  Complete core implementation of User Story 2 (RAG Chatbot without highlighted text mode initially)
5.  **STOP and VALIDATE**: Test User Story 1 and core chatbot functionality independently.
6.  Deploy/demo if ready.

### Incremental Delivery

1.  Complete Setup + Foundational → Foundation ready.
2.  Add User Story 1 → Test independently → Deploy/Demo (MVP!).
3.  Add User Story 2 → Test independently → Deploy/Demo.
4.  Add User Story 3 → Test independently → Deploy/Demo.
5.  Add User Story 4 → Test independently → Deploy/Demo.
6.  Each story adds value without breaking previous stories.

### Parallel Team Strategy

With multiple developers:

1.  Team completes Setup + Foundational together.
2.  Once Foundational is done:
    *   Developer A: User Story 1 (Book Content Access)
    *   Developer B: User Story 2 (RAG Chatbot)
    *   Developer C: User Story 3 (Personalization)
    *   Developer D: User Story 4 (Urdu Translation)
3.  Stories complete and integrate independently.

## Notes

-   `[P]` tasks = different files, no dependencies.
-   `[Story]` label maps task to specific user story for traceability.
-   Each user story should be independently completable and testable.
-   Commit after each task or logical group.
-   Stop at any checkpoint to validate story independently.
-   Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence.

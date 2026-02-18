---
id: 1
title: "ai-todo-chatbot-constitution-update"
stage: "constitution"
date_iso: "2026-02-03"
surface: "agent"
model: "claude-sonnet-4-5-20250929"
feature: "ai-todo-chatbot"
branch: "main"
user: "user"
command: "/sp.constitution AI Todo Chatbot Integration for Phase III-Todo Hackathon: AI Todo Chatbot"
labels: ["constitution", "ai-integration", "chatbot", "todo-app"]
spec: null
ticket: null
adr: null
pr: null
files_yaml: |
  - .specify/memory/constitution.md
tests_yaml: []
prompt_text: |
  AI Todo Chatbot Integration for Phase III-Todo Hackathon: AI Todo Chatbot

  Target Audience: Hackathon judges evaluating cutting-edge agentic AI integration, developers building intelligent productivity tools, and AI agents (claude code) implementing via Speckit-plus in a mono-repo.


  Focus: Create a comprehensive, authoritative constitution that seamlessly integrates a powerful AI-powered chatbot into the existing phase-2 fullstack backend (FastAPI + Neon DB + BetterAuth). The chatbot must handle all core basic CRUD and additional facilities through natural language, provide user email info from the logged-in session, and offer full conversational control. Replace OpenAI agents SDK with Cohere's API for AI logic - adapt any agent-like code to use Cohere's chat/completions endpoint for tool calling and reasoning. This document serves as the foundational governance for Phase III, ensuring stateless architecture, MCP tools for task operations and persistent conversation state in the database.

  Success Criteria:
  Defines a chatbot with full functionality: natural language task management (CRUD + toggle task completion), user email queries (e.g. "Who am I?" -> "Logged in as example@email.com"), confirmation, error handling and graceful responses.
  Integrates seamlessly into existing backend: single stateless /api/{user_id}/chat endpoint, MCP tools exposed, Cohere API for Ai reasoning/tool invocation.
  Adapts OpenAI-style agent behavior to Cohere API: use Cohere's chat endpoint for multi-turn conversations with tool calls.
  Ensures multi-user security: JWT auth for user_id, task isolation, conversation persistence per user.
  Generates a complete markdown file (constitution.md) version v3.0 placed at repository root - ready to guide all phase III specs, plans agents and implementations.
  Resulting chatbot feels intelligent, helpful and production-ready: handling complex queries (e.g. "Add weekly meeting and list pending tasks"), try chaining tools.

  Constraints:
  Format: Markdown with deeply structured sections (Project overview, Core requirements, Chatbot functionality and Natural Language handling, Authentication and security, Non-functional requirements, technology stack and tools, development workflow, monorepo updates, Database extensions, MCP tool specifications, Cohere API adaptations, Guiding principles, deliverables and success criteria).
  Version v3.0 (phase III), include current date (february 03, 2026).
  Strictly integrate into existing monorepo: extend /backend with MCP server and chat endpoint; add ChatKit to /frontend if needed.
  Dependencies limited to: Existing stack (FastAPI, SQLModel, Neon PostgreSQL, BetterAuth) + Cohere API (for AI chat/completions). Official MCP SDK (for todo), no additional frameworks.
  Cohere adaptation: Use Cohere's API key for all AI calls; simulate agent/tool-calling by structuring prompts to reason stepwise and output tool invocation JSON.
  Statelss: no server state - persist conversations/messages in DB.
  No manual coding: All via claude code agents/skills.
  Keep concise yet exhaustive (under 3000 words).
  Reference phase I/II briefly as completed foundation.

  Specific Sections Required:
  Project Overview - Summarize evolution to AI chatbot, objective: natural language task management with full functionality.
  Core Requirements - Conversational interface for 5 basic features, user email queries, stateless endpoint.
  Chatbot functionality and natural language handling - detail flows, examples (e.g. "Add tasks" -> add_task tool), confirmations, errors.
  Authentication and security - JWT for user_id/email extraction, isolation in tools/conversations.
  Non-functional requirements - Clean code, async ops, scalability, graceful errors.
  Technology stack and tools - extend phase II: Cohere API for AI, MCP SDK for tools, ChatKit frontend.
  Development Workflow - Agentic: spec -> plain -> tasks -> Claude Code; Cohere API key usage.
  Monorepo updates - Extend structure: add chatbot routes, DB models (Conversation, Message).
  Database Extensions - New models: Conversation (user_id,id), Message (conversation_id, role, context).
  MCP tools specifications - Exact 5 tools with params/returns, stateless DB interaction.
  Cohere API Adaptation - Detail how to adapt agent logic: prompt Cohere for reasoning/tool calls, parse JSON output.
  Guiding Principles - AI-first, stateless, security, no manual code, hackathon transparency.
  Deliverables and success criteria - Working chatbot, repo updates, demo: natural queries handle full features.

  Environment Variables:
  Cohere_API_KEY=your_cohere_api_key_here (for AI calls)
  Database_URL=postgresql+asyncpg://username:password@hostname:port/database_name
  Use existing Better_AUTH_SECRET

  Generate immediately - this constitution must guarantee a seamless, intelligent, error-free chatbot integration that elevates the fullstack app to flagship AI status. Perfection in every detail.
response_text: |
  Created comprehensive constitution for AI Todo Chatbot Integration (Phase III) with all required sections:
  - Project Overview detailing evolution to AI chatbot
  - Core Requirements for conversational interface and user identification
  - Chatbot functionality with natural language examples
  - Authentication and security with JWT implementation
  - Non-functional requirements for performance and scalability
  - Technology stack extending Phase II with Cohere API
  - Development workflow for agentic development
  - Monorepo updates with new structure
  - Database extensions for Conversation and Message models
  - MCP tool specifications for 5 core tools (add_task, list_tasks, update_task, delete_task, get_user_email)
  - Cohere API adaptation details
  - Guiding principles for AI-first development
  - Deliverables and success criteria for working chatbot

  Updated constitution version to 3.0.0 with date 2026-02-03, reflecting the major shift to AI chatbot integration from previous full-stack web app focus.
outcome: "Successfully created Phase III constitution for AI Todo Chatbot Integration, replacing the Phase II full-stack web app constitution. The new constitution establishes the governance framework for integrating AI-powered chatbot functionality with natural language processing, Cohere API integration, and MCP tool specifications."
evaluation: "The constitution comprehensively addresses all specified requirements including conversational interface, user identification queries, stateless architecture, AI-powered reasoning with Cohere API, and multi-user security isolation. All required sections have been included with appropriate technical details."
---

# AI Todo Chatbot Integration Constitution Update

## Summary
Updated the project constitution from v2.0.0 (full-stack web app) to v3.0.0 (AI chatbot integration) to govern Phase III development.

## Changes Made
- Completely revised constitution to focus on AI chatbot integration
- Added new principles: AI-First Development, Multi-User Security Isolation, Stateless Architecture, Cohere AI Integration, MCP Tool Integration, Conversational Interface Design
- Included detailed MCP tool specifications for 5 core functions
- Added database extension models for conversation persistence
- Integrated Cohere API adaptation strategies
- Maintained security and authentication requirements

## Files Modified
- `.specify/memory/constitution.md`: Updated to v3.0.0 with AI chatbot focus

## Next Steps
- Use this constitution to guide Phase III specifications
- Implement the specified MCP tools for AI integration
- Develop Cohere API integration for natural language processing
- Create conversation persistence models in the database
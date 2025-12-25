# Project Documentation: Kasparro Agentic Content System

## 1. Problem Statement

The objective is to design a modular agentic automation system that autonomously transforms raw, unstructured product data into structured, machine-readable JSON content (FAQ, Product, and Comparison pages).

The system addresses the need for reliable generative workflows by moving beyond monolithic "GPT wrappers." It utilizes multi-agent orchestration, reusable logic blocks, and strict schema enforcement to ensure separation of concerns and engineering correctness.

## 2. Solution Overview

I implemented a Sequential Multi-Agent Pipeline (DAG) in Python. The system progressively builds a shared state object, ensuring data integrity at every step.

**Key Architectural Features:**

- **Type-Safe Architecture**: Uses Pydantic models to define strict input/output contracts (Templates), guaranteeing valid JSON.

- **State Management**: A central WorkflowState object passes data between agents, eliminating hidden global variables.

- **Code-Augmented Generation**: A hybrid design that uses Agents for semantic tasks (understanding content) and standard Python functions for rule-based tasks (generating fixed competitor data), ensuring the system is both creative and reliable.

- **Modular Design**: Agents are decoupled; parsing logic is independent of generation logic.

## 3. Scopes & Assumptions

**Input**: Single product unstructured data (JSON-like text).

**Output**: Three specific JSON files (faq.json, product_page.json, comparison_page.json).

**Agents**: Analyst (Parser), FAQ Researcher (Brainstorming), Writer (Assembly).

**Assumption**: Competitor data is generated via deterministic logic blocks to simulate a database lookup.

## 4. System Design (Mandatory)

### 4.1 Architecture Overview

The system is architected as a Sequential Directed Acyclic Graph (DAG) pipeline. Unlike monolithic LLM wrappers, this design enforces a linear, state-aware workflow where data is progressively enriched by specialized agents and deterministic logic blocks.

**Execution Flow:**

Raw Input → Structure (Analyst) → Augmentation (Logic) → Research (FAQ) → Assembly (Writer) → JSON Output

### 4.2 Component Responsibilities

| Component | Type | Responsibility |
|-----------|------|----------------|
| WorkflowState | State Object | The single source of truth that travels through the pipeline, eliminating hidden global state and ensuring thread safety. |
| Analyst Agent | Intelligent Node | Extraction & Sanitation. Parses raw unstructured text and maps it to the strict ProductData Pydantic schema. |
| Logic Block | Deterministic Node | Business Rule Execution. A pure Python module that generates synthetic competitor data (DullSkin Serum) based on fixed logic, ensuring zero hallucinations for critical data. |
| FAQ Agent | Intelligent Node | User Research. Analyzes product attributes (ingredients, side effects) to brainstorm 15 distinct, categorized user questions. |
| Writer Agent | Intelligent Node | Content Assembly & Compliance. Aggregates the structured product data, competitor data, and research questions to fill the final JSON templates. Includes a deterministic safety check for banned terms. |

### 4.3 Data Strategy (Type-Safe)

**Ingestion**: OpenAI Structured Output forces raw input into validated Python objects immediately.

**Logic Injection**: Competitor data is injected via code, not LLM generation, ensuring factual accuracy.

**Output Enforcement**: Final JSONs are strictly constrained to FAQPage and ProductPage models, preventing schema errors.

### 4.4 Modularity

The codebase decouples logic (src/utils) from agents (src/agents), allowing new nodes (e.g., SEO Agent) to be added to the pipeline without refactoring the core graph.


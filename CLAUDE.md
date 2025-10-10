# Project Guide for AI Assistants

This document provides guidance for AI assistants (like Claude) to effectively contribute to this repository.

## 1. Project Overview

*(**TODO:** Briefly describe the project's purpose, goals, and target audience. What problem does it solve?)*

---

## 2. Getting Started

### Prerequisites

*(**TODO:** List any required software, tools, or dependencies that must be installed before setting up the project, including version numbers.)*

- Node.js (v18.x or later)
- pnpm (v8.x or later)
- Docker (v20.x or later)

### Installation and Setup

*(**TODO:** Provide step-by-step instructions to install dependencies and configure the local development environment.)*

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    ```
2.  Navigate to the project directory:
    ```bash
    cd <project-directory>
    ```
3.  Install dependencies:
    ```bash
    pnpm install
    ```

---

## 3. Development Workflow

### Running the Application

-   **Development:** `pnpm dev` - Starts the development server with hot-reloading.
-   **Production:** `pnpm start` - Builds and starts the production server.

### Running Tests

-   **Unit Tests:** `pnpm test:unit` - Executes all unit tests.
-   **End-to-End (E2E) Tests:** `pnpm test:e2e` - Runs the E2E test suite.
-   **All Tests:** `pnpm test` - Runs all tests.

---

## 4. Architecture and Conventions

### Tech Stack

*(**TODO:** List the primary frameworks, libraries, and technologies used.)*

-   **Frontend:** Next.js, React, TypeScript
-   **Styling:** Tailwind CSS
-   **State Management:** Zustand
-   **Backend:** Node.js, Express
-   **Database:** PostgreSQL

### Code Style and Linting

-   This project uses **ESLint** for code quality and **Prettier** for formatting.
-   Run `pnpm lint` to check for issues and `pnpm format` to format all files.
-   Please ensure all contributions adhere to the established rules.

### Directory Structure

*(**TODO:** Provide an overview of the key directories and their purpose.)*

\`\`\`
/
├── .claude/      # AI assistant configuration and instructions
├── src/
│   ├── components/ # Reusable UI components
│   ├── lib/        # Shared utilities and helpers
│   ├── pages/      # Next.js pages and API routes
│   └── styles/     # Global styles
├── public/       # Static assets
└── ...
\`\`\`

---

## 5. How to Contribute

1.  **Create an Issue:** Before starting work, please create a GitHub issue describing the proposed change.
2.  **Create a Feature Branch:** `git checkout -b feat/your-feature-name`
3.  **Commit Changes:** Write clear, concise commit messages.
4.  **Push and Open a Pull Request:** Ensure all tests and lint checks pass before requesting a review.

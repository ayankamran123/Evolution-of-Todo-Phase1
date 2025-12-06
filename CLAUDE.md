# Claude Code Usage Guidelines

This document provides guidelines for using Claude Code within this project.

## Project Context

This project (`in-memory-item-tracker`) is developed using Spec-Driven Development (SDD) principles. The specification, plan, and tasks are located in the `specs/item-tracker/` directory.

## Key Claude Code Commands and Workflows

-   **`/sp.specify`**: Used to create or update the feature specification (`specs/item-tracker/spec.md`).
-   **`/sp.plan`**: Used to generate the architectural and implementation plan (`specs/item-tracker/plan.md`).
-   **`/sp.tasks`**: Used to break down the plan into atomic, actionable tasks (`specs/item-tracker/tasks.md`).
-   **`/sp.implement`**: Used to execute the implementation tasks. This typically involves writing code, updating the todo list, and potentially using other tools like `Read`, `Write`, `Edit`, and `Bash`.
-   **`/sp.phr`**: Critical for documenting every significant AI exchange. PHRs are stored in `history/prompts/item-tracker/`.
-   **`TodoWrite`**: Used extensively to manage and track implementation progress. Always keep the todo list up-to-date.
-   **`Bash`**: For general terminal operations (e.g., `mkdir`, `python3 src/phase_1/main.py`). Avoid for file operations where dedicated tools exist.
-   **`Read`, `Write`, `Edit`**: For direct file manipulation. Always prefer `Edit` over `Write` for existing files.
-   **`AskUserQuestion`**: To clarify ambiguous requirements or present choices to the user.

## Important Considerations

-   **PHR Creation**: Ensure a PHR is created for every major interaction or completed phase, capturing the full prompt and a concise response snapshot.
-   **Todo List Management**: Maintain an accurate and up-to-date todo list. Mark tasks as `in_progress` when starting and `completed` immediately upon finishing.
-   **File Paths**: When modifying code, always reference files using their absolute paths or paths relative to the project root.

# In-Memory Interactive Item Tracker

This is a console-based in-memory item tracker application with CRUD, search, filtering, and completion features.

## Setup and Run

1.  **Ensure Python 3.13+ is installed.**
2.  **Navigate to the project directory.**
3.  **Run the application:**
    ```bash
    python3 src/phase_1/main.py
    ```

## Usage Examples

-   **Add an item:**
    `add "Milk" "Fresh dairy milk" 2.50 2 "Groceries"`
-   **Delete an item:**
    `delete 1`
-   **Update an item:**
    `update 1 price 3.00`
    `update 1 status true`
-   **View all items:**
    `view`
-   **Mark an item complete/pending:**
    `complete 1`
-   **Filter items:**
    `filter status pending category "Groceries"`
-   **Search items:**
    `search "milk"`
-   **Sort items:**
    `sort price desc`
-   **Clear completed items:**
    `clear_completed`
-   **Get category totals:**
    `category_totals`
-   **Get help:**
    `help`
-   **Exit the application:**
    `exit`

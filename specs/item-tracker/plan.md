# Project Phase 1: In-Memory Interactive Item Tracker (Console App) - Implementation Plan

## Purpose
Generate a structured step-by-step implementation plan for Claude Code to create a professional in-memory item tracker.

## Implementation Plan

### Step 1: Setup Project Structure
- Create project-root/
- Add folders: `src/phase_1/`, `specs/phase_1/`, `history/adr/`, `history/prompts/`
- Add `Constitution.md`, `README.md`, `CLAUDE.md`

### Step 2: Define Data Model
- Create `Item` class with attributes:
    - `id`: int (auto-increment)
    - `name`: string
    - `description`: string
    - `price`: float
    - `quantity`: int
    - `category`: string
    - `status`: boolean (complete/pending)
    - `created_at`: timestamp
    - `updated_at`: timestamp
- Define in-memory storage: list or dict (e.g., `dict[int, Item]`)

### Step 3: Implement Core Functions
- `add_item(name, description, price, quantity, category)`
- `delete_item(item_id)`
- `update_item(item_id, name, description, price, quantity, category, status)`
- `view_items()`
- `complete_item(item_id)`
- `filter_items(status=None, category=None, min_price=None, max_price=None)`
- `search_items(keyword)`
- `help_menu()`

### Step 4: Input Handling & Validation
- Ensure `name` is required
- Validate numeric fields: `price >= 0`, `quantity >= 1`
- Handle invalid IDs gracefully (e.g., item not found)
- Provide user-friendly error messages

### Step 5: Console Interface
- Command parser for:
    - `add`, `delete`, `update`, `view`, `complete`, `filter`, `search`, `help`
- Colored output:
    - Pending items → Yellow
    - Completed items → Green
- Clear formatting for table-like display of items

### Step 6: Timestamp & History Tracking
- Record `created_at` and `updated_at` automatically on creation
- Update `updated_at` timestamp on modifications
- Optional: Undo last action (store history stack) - *This will be considered for future phases if deemed necessary.*

### Step 7: Optional Pro-Level Enhancements
- Sort items by ID, name, price, or timestamp
- Category-wise totals (sum of prices)
- Clear completed items command
- Quick help hints

### Step 8: Testing & Demo
- Example input/output for each feature
- Validate all edge cases
- Ensure smooth user experience
- Demo scenario:
    - `add "pizza" "" 1000 1 "Food"`
    - `add "burger" "" 500 1 "Food"`
    - `update 1 price 1200`
    - `complete 2`
    - `view`
    - `filter category "Food"`
    - `search "pizza"`
    - `delete 2`
    - `view`

### Step 9: Ready for AI Extensions
- Mark placeholders for Phase 2 AI-powered features:
    - Recurring items
    - Natural language commands
    - Multi-language support

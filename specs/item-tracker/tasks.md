# Project Phase 1: In-Memory Interactive Item Tracker (Console App) - Tasks

## Purpose
Break Phase 1 plan into atomic actionable tasks for Claude Code.

## Tasks

### 1. Project Setup
- [ ] Initialize project folders and files
    - [ ] `project-root/`
    - [ ] `src/phase_1/`
    - [ ] `specs/phase_1/`
    - [ ] `history/adr/`
    - [ ] `history/prompts/`
    - [ ] `Constitution.md`
    - [ ] `README.md`
    - [ ] `CLAUDE.md`
- [ ] Configure Python environment (3.13+)

### 2. Data Model
- [ ] Implement `Item` class with fields:
    - [ ] `id`: int (auto-increment)
    - [ ] `name`: string
    - [ ] `description`: string
    - [ ] `price`: float
    - [ ] `quantity`: int
    - [ ] `category`: string
    - [ ] `status`: boolean (complete/pending)
    - [ ] `created_at`: timestamp
    - [ ] `updated_at`: timestamp
- [ ] Setup in-memory storage: `dict[int, Item]`
- [ ] Add auto-increment logic for item IDs

### 3. Add Item Feature
- [ ] Implement `add_item(name, description, price, quantity, category)` function
- [ ] Validate inputs: `name` required, `price >= 0`, `quantity >= 1`
- [ ] Append new item to in-memory storage
- [ ] Set `created_at` and `updated_at` timestamps
- [ ] Return confirmation message with new item's ID

### 4. Delete Item Feature
- [ ] Implement `delete_item(item_id)` function
- [ ] Validate if item with `item_id` exists
- [ ] Remove item from storage
- [ ] Return confirmation message
- [ ] Handle invalid/non-existing IDs gracefully

### 5. Update Item Feature
- [ ] Implement `update_item(item_id, name=None, description=None, price=None, quantity=None, category=None, status=None)` function
- [ ] Validate if item with `item_id` exists
- [ ] Validate inputs (e.g., `name` not empty if provided, numeric fields constraints)
- [ ] Update specified item fields
- [ ] Update `updated_at` timestamp
- [ ] Return confirmation message
- [ ] Handle invalid/non-existing IDs gracefully

### 6. View Items Feature
- [ ] Implement `view_items()` function
- [ ] Display all items with table-like formatting:
    - [ ] ID | Name | Description | Price | Quantity | Category | Status | Created_at | Updated_at
- [ ] Color-code status:
    - [ ] Pending → Yellow
    - [ ] Completed → Green
- [ ] Handle empty item list gracefully with a "No items available." message

### 7. Mark as Complete Feature
- [ ] Implement `complete_item(item_id)` function
- [ ] Validate if item with `item_id` exists
- [ ] Toggle item status (`completed: True`/`False`)
- [ ] Update `updated_at` timestamp
- [ ] Return confirmation message with new status

### 8. Filter Items Feature
- [ ] Implement `filter_items(status=None, category=None, min_price=None, max_price=None)` function
- [ ] Validate filter inputs (e.g., `status` is 'completed' or 'pending', `min_price <= max_price`)
- [ ] Return filtered items with formatted display
- [ ] Handle no matching items with a "No items match the specified criteria." message

### 9. Search Items Feature
- [ ] Implement `search_items(keyword)` function
- [ ] Match `keyword` (case-insensitive) in item `name` or `description`
- [ ] Return matching items with formatted display
- [ ] Handle no matches with a "No items found matching 'keyword'." message

### 10. Help Menu
- [ ] Implement `help_menu()` function
- [ ] List all commands with usage examples
- [ ] Optional: Add colored hints for commands

### 11. Input Handling & Console Loop
- [ ] Implement command parser for:
    - [ ] `add`, `delete`, `update`, `view`, `complete`, `filter`, `search`, `help`
- [ ] Validate user commands and arguments dynamically
- [ ] Provide friendly error messages for invalid inputs/commands
- [ ] Implement main console loop for continuous interaction

### 12. Optional Pro-Level Enhancements
- [ ] Implement sorting functionality for items by ID, name, price, or timestamp
- [ ] Implement "Clear completed items" command
- [ ] Implement category-wise total price calculation

### 13. Testing & Demo
- [ ] Run example scenarios for each feature:
    - [ ] `add "pizza" "" 1000 1 "Food"`
    - [ ] `add "burger" "" 500 1 "Food"`
    - [ ] `update 1 price 1200`
    - [ ] `complete 2`
    - [ ] `view`
    - [ ] `filter category "Food"`
    - [ ] `search "pizza"`
    - [ ] `delete 2`
    - [ ] `view`
- [ ] Confirm all features work correctly and handle edge cases as specified
- [ ] Ensure smooth user experience during demo

### 14. Documentation
- [ ] Update `README.md` with instructions on how to run and use the application
- [ ] Add `CLAUDE.md` with Claude Code usage guidelines for the project
- [ ] Include example commands and expected output in documentation

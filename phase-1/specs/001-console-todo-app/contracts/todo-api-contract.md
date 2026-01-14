# Todo API Contract: In-Memory Console Application

## Overview
This document defines the functional contracts for the in-memory console-based todo application. Since this is a console application, these contracts represent the internal function signatures and behaviors rather than HTTP APIs.

## Core Operations

### 1. Create Todo
**Function**: `create_todo(title: str, description: str = None) -> dict`
- **Purpose**: Creates a new todo item in memory
- **Inputs**:
  - `title` (string, required): Title of the todo item (1-200 characters)
  - `description` (string, optional): Optional description (max 1000 characters)
- **Output**: Todo object with id, title, description, and completed status
- **Behavior**:
  - Generates unique UUID for the new todo
  - Sets completed status to False by default
  - Adds todo to in-memory collection
- **Errors**: Raises ValueError if title is empty

### 2. Get All Todos
**Function**: `get_all_todos() -> list`
- **Purpose**: Retrieves all todo items from memory
- **Inputs**: None
- **Output**: List of all todo objects
- **Behavior**: Returns complete list of todos in memory
- **Errors**: None

### 3. Get Todo by ID
**Function**: `get_todo_by_id(todo_id: str) -> dict`
- **Purpose**: Retrieves a specific todo by its ID
- **Inputs**:
  - `todo_id` (string, required): UUID of the todo to retrieve
- **Output**: Single todo object
- **Behavior**: Finds and returns the todo with matching ID
- **Errors**: Raises KeyError if todo ID not found

### 4. Update Todo
**Function**: `update_todo(todo_id: str, title: str = None, description: str = None) -> dict`
- **Purpose**: Updates properties of an existing todo
- **Inputs**:
  - `todo_id` (string, required): UUID of the todo to update
  - `title` (string, optional): New title if provided
  - `description` (string, optional): New description if provided
- **Output**: Updated todo object
- **Behavior**: Updates only provided fields, leaves others unchanged
- **Errors**: Raises KeyError if todo ID not found, ValueError if title becomes empty

### 5. Toggle Todo Completion
**Function**: `toggle_completion(todo_id: str) -> dict`
- **Purpose**: Switches the completion status of a todo
- **Inputs**:
  - `todo_id` (string, required): UUID of the todo to toggle
- **Output**: Updated todo object with toggled completion status
- **Behavior**: Changes completed status from True to False or vice versa
- **Errors**: Raises KeyError if todo ID not found

### 6. Delete Todo
**Function**: `delete_todo(todo_id: str) -> bool`
- **Purpose**: Removes a todo from memory
- **Inputs**:
  - `todo_id` (string, required): UUID of the todo to delete
- **Output**: Boolean indicating successful deletion
- **Behavior**: Removes the todo from the in-memory collection
- **Errors**: Raises KeyError if todo ID not found

## Data Validation Contracts

### Input Validation
- **Title**: Must be 1-200 characters, cannot be empty or whitespace only
- **Description**: Max 1000 characters, can be empty
- **ID**: Must be valid UUID format when referencing existing todos
- **Completion Status**: Boolean values only (True/False)

### Error Handling
- Functions raise specific exceptions with descriptive messages
- Invalid inputs result in appropriate error types (ValueError, KeyError)
- Application state remains unchanged when errors occur

## In-Memory Storage Contract
- All data exists only in Python runtime memory
- Data is lost when application terminates
- Thread safety: Not required for single-user console application
- Concurrent access: Not applicable for single-user application
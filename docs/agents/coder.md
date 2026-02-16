# Coder Agent

The Coder is a specialized worker focused on software engineering tasks.

## Role
- Writing code.
- Editing files.
- Running tests.
- Managing Git repositories.

## Implementation
- **File**: `src/agents/coder.py`
- **Node**: `coder_node`
- **Model**: Gemini 2.0 Flash (Temperature 0)

## Tools
The Coder has access to the following tool sets:
- **`src.skills.git`**: `clone_repo`, `create_branch`, `create_pr`.
- **`src.skills.editor`**: `read_file`, `write_file`, `list_dir`.

## Workflow
1.  Receive task from Supervisor (e.g., "Fix bug in app.py").
2.  Use `read_file` to understand context.
3.  Use `write_file` to apply fixes.
4.  (Ideally) Run tests to verify.
5.  Return result message to Supervisor.

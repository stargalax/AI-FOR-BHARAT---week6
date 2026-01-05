---
inclusion: fileMatch
fileMatchPattern: "**/*.py"
---

# Python Development Standards

## Code Style
- Follow PEP 8 style guidelines strictly
- Use type hints for function parameters and return values
- Maximum line length: 88 characters (Black formatter standard)
- Use descriptive variable and function names

## Documentation
- Add docstrings to all classes and public methods
- Use Google-style docstrings format
- Include parameter types and descriptions
- Document return values and exceptions

## Error Handling
- Use specific exception types rather than generic Exception
- Provide meaningful error messages
- Log errors appropriately for debugging

## Testing Considerations
- Write testable code with clear separation of concerns
- Avoid hardcoded values - use configuration or parameters
- Mock external dependencies in tests

## AWS Decision Engine Specific
- Maintain the scoring methodology consistency
- Ensure all new services follow the established scoring pattern
- Keep workload requirements backward compatible
- Validate scoring ranges (0-100) in all scoring methods
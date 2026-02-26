---
name: app-quality-json-security-tests
description: Improve application code quality by addressing common patterns: json syntax errors, security vulnerabilities, test failures. Use when generating or validating applications to avoid these 3 common error patterns. Apply whenever you're creating new apps, reviewing code, or fixing quality issues.
---

# Application Quality Skill v1

Generated: 2026-02-26

## When to Use This Skill

Apply this skill when:
- Generating new applications
- Validating existing code
- Reviewing code quality
- Fixing common errors
- Creating configuration files
- Handling sensitive data
- Writing tests

This skill addresses 3 patterns identified across multiple applications.

## Error Patterns to Avoid

### 1. JSON Syntax Errors [HIGH]

**Why this matters**: Occurred 5 times across 3 apps

**The Problem**:
Invalid JSON formatting in configuration files causes parsing failures and runtime errors.

**The Solution**:
Add JSON validation before processing. Use try-except blocks and provide clear error messages.

**How to Prevent**:
Use JSON schema validation and linting tools before committing code.

**Implementation**:
```
Always validate JSON files before parsing. Use try-except blocks and provide clear error messages.
When generating JSON:
1. Use proper escaping for strings
2. Validate with json.loads() before writing
3. Use json.dumps() with indent=2 for readability
4. Test with edge cases (special characters, unicode, empty values)
```

**Example**:

❌ Bad:
```json
{
  "key": "value with unescaped "quotes"",
  "path": "C:\Users\file.txt"
}
```

✅ Good:
```json
{
  "key": "value with escaped \"quotes\"",
  "path": "C:\\Users\\file.txt"
}
```

---

### 2. Security Vulnerabilities [CRITICAL]

**Why this matters**: Occurred 3 times across 2 apps

**The Problem**:
Hardcoded secrets, API keys, and passwords in source code create security risks.

**The Solution**:
Use environment variables and secure configuration management.

**How to Prevent**:
Never hardcode credentials. Always use environment variables or secure vaults.

**Implementation**:
```
Never hardcode secrets, API keys, or passwords. Always use environment variables or secure configuration:
- Use os.getenv('API_KEY') instead of API_KEY = "abc123"
- Create .env.example with placeholder values
- Add .env to .gitignore
- Document required environment variables in README
- Use secrets management tools for production
```

**Example**:

❌ Bad:
```python
API_KEY = "sk-1234567890abcdef"
DB_PASSWORD = "admin123"
```

✅ Good:
```python
import os
API_KEY = os.getenv('API_KEY')
DB_PASSWORD = os.getenv('DB_PASSWORD')

if not API_KEY:
    raise ValueError("API_KEY environment variable not set")
```

---

### 3. Test Failures [MEDIUM]

**Why this matters**: Occurred 2 times across 2 apps

**The Problem**:
Applications lack tests or have insufficient test coverage, leading to undetected bugs.

**The Solution**:
Write comprehensive tests alongside code. Aim for >70% coverage.

**How to Prevent**:
Follow test-driven development practices. Write tests before or alongside implementation.

**Implementation**:
```
Always include tests for core functionality. Aim for >70% test coverage:
- Write unit tests for individual functions
- Write integration tests for workflows
- Test edge cases and error conditions
- Use descriptive test names
- Run tests before committing
```

**Example**:

❌ Bad: No tests

✅ Good:
```python
def test_main_function():
    result = main_function()
    assert result is not None
    assert isinstance(result, dict)
    
def test_error_handling():
    with pytest.raises(ValueError):
        main_function(invalid_input)
```

---

## Implementation Guidelines

When generating applications:

1. **JSON Syntax Errors**: Always validate JSON files before parsing. Use try-except blocks and provide clear error messages.
2. **Security Vulnerabilities**: Never hardcode secrets, API keys, or passwords. Always use environment variables or secure configuration.
3. **Test Failures**: Always include tests for core functionality. Aim for >70% test coverage.

## Pre-Generation Checklist

Before starting code generation:
- [ ] Understand all requirements
- [ ] Plan file structure
- [ ] Identify security concerns
- [ ] Plan validation approach
- [ ] Determine test strategy

## During Generation

- Validate JSON as you create it (use json.loads() to verify)
- Use environment variables for all secrets
- Create all required files upfront
- Include error handling with try-except blocks
- Write tests alongside code
- Add input validation
- Document environment variables needed

## Post-Generation Validation

- [ ] All required files present
- [ ] JSON files are valid (run through json.loads())
- [ ] No hardcoded secrets (search for common patterns)
- [ ] Dependencies specified with versions
- [ ] Tests included and passing
- [ ] Documentation complete
- [ ] Error handling implemented
- [ ] Environment variables documented

## Success Metrics

Track improvement by monitoring:
- Error occurrence rate (target: <5%)
- Pattern recurrence (target: 0%)
- Validation pass rate (target: >95%)
- Overall quality scores (target: A grade)
- Test coverage (target: >70%)

## Common Mistakes to Avoid

- **JSON Syntax Errors**: Invalid JSON formatting in configuration files
- **Security Vulnerabilities**: Hardcoded secrets or security issues
- **Test Failures**: Tests not passing or missing

## Version Information

- **Version**: v1
- **Patterns Addressed**: 3
- **Severity**: 1 critical, 1 high, 1 medium
- **Generated**: 2026-02-26
- **Status**: Active

## Applying This Skill

### For Cursor IDE
```bash
cp SKILL_v1.md ~/.cursor/skills/app-quality-json-security-tests.md
```

### For Custom AI Systems
Include this skill in your system prompt or context.

### For Team Use
Share this skill with your team and integrate into code review processes.

---

**Remember**: These patterns were learned from real errors. Following this skill will help you avoid the same mistakes.

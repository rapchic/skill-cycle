# Skill Updater Guide

Tips and best practices for generating and using skill updates.

## The Learning Cycle

```
1. Test (3+ apps) → 2. Analyze → 3. Generate → 4. Apply → 5. Test Again → 6. Measure → Repeat
```

## Commands

### Analyze Patterns

```bash
python3 skill_updater.py analyze
```

**Output:**
```
📊 json_syntax
   Count: 5
   Severity: HIGH
   Apps: APP001, APP002, APP003

📊 security_issue
   Count: 3
   Severity: CRITICAL
   Apps: APP002, APP003
```

**When to analyze:**
- After running 3+ tests
- When you see recurring errors
- Before generating a new skill

### Generate Skills

```bash
python3 skill_updater.py generate
```

**Creates:** `skills/app-quality-<patterns>/SKILL.md` with:
- YAML frontmatter (name, description for triggering)
- Error patterns with examples
- Issue descriptions and solutions
- Prevention strategies
- Implementation guidelines with code examples
- Pre/during/post generation checklists
- Success metrics

**When to generate:**
- Critical patterns: 1+ occurrences
- High patterns: 2+ occurrences
- Medium patterns: 3+ occurrences

### Measure Effectiveness

```bash
python3 skill_updater.py measure --version v1
```

**Output:**
```
Patterns Addressed: 4
Resolved: 3
Still Occurring: 1
Effectiveness Rate: 75.0%
```

**Interpretation:**
- 80-100%: Excellent ✅
- 50-79%: Good ✅
- <50%: Needs refinement ⚠️

### View Evolution

```bash
python3 skill_updater.py report
```

Shows all skill versions, patterns addressed, and effectiveness over time.

### List Skills

```bash
python3 skill_updater.py list
```

Shows all generated skill files with metadata.

## Best Practices

### 1. Collect Sufficient Data

**Run at least 3-5 tests before generating skills:**

```bash
for i in {1..5}; do
  python3 automate_test.py --evaluate test-apps/app$i --app-id APP00$i
done
```

**Why:** Need multiple occurrences to identify true patterns vs one-off errors.

### 2. Focus on High-Severity First

Generate skills when:
- **Critical**: 1+ occurrences (security issues, data loss)
- **High**: 2+ occurrences (JSON errors, missing files)
- **Medium**: 3+ occurrences (test failures, style issues)

### 3. Apply Incrementally

Don't apply all skills at once:
1. Apply skill v1
2. Test thoroughly (3-5 apps)
3. Measure effectiveness
4. Then apply v2

**Why:** Isolate which skills actually help.

### 4. Always Measure

After applying a skill:

```bash
python3 skill_updater.py measure --version v1
```

If effectiveness < 50%, review and refine the skill before continuing.

### 5. Iterate Continuously

The learning never stops:
- Collect → Analyze → Generate → Apply → Measure → Repeat

Each cycle improves quality.

## Pattern Types

The system recognizes these patterns:

| Pattern | Severity | Example |
|---------|----------|---------|
| `json_syntax` | High | Invalid JSON formatting |
| `security_issue` | Critical | Hardcoded secrets |
| `missing_file` | Medium | Required files not present |
| `test_failure` | Medium | Tests not passing |
| `dependency_error` | High | Missing dependencies |
| `invalid_config` | Medium | Incorrect configuration |

## Skill File Format

Generated skills follow this structure:

```markdown
---
name: app-quality-json-security-tests
description: Improve application code quality by addressing common patterns: json syntax errors, security vulnerabilities, test failures. Use when generating or validating applications.
---

# Application Quality Skill v1

## When to Use This Skill
- Generating new applications
- Validating existing code
- Reviewing code quality

## Error Patterns to Avoid

### 1. JSON Syntax Errors [HIGH]

**Why this matters**: Occurred 5 times across 3 apps

**The Problem**: Invalid JSON formatting causes parsing failures

**The Solution**: Add JSON validation before processing

**How to Prevent**: Use JSON schema validation and linting

**Implementation**:
```
Always validate JSON files before parsing.
Use json.loads() to verify syntax.
```

**Example**:
❌ Bad:
```json
{"key": "value with unescaped "quotes""}
```

✅ Good:
```json
{"key": "value with escaped \"quotes\""}
```

## Implementation Guidelines
1. **JSON Syntax**: Validate all JSON before processing
2. **Security**: Use environment variables for secrets
3. **Tests**: Include tests for core functionality

## Pre-Generation Checklist
- [ ] Understand requirements
- [ ] Plan file structure
- [ ] Identify security concerns

## During Generation
- Validate JSON as you create it
- Use environment variables for secrets
- Write tests alongside code

## Post-Generation Validation
- [ ] All required files present
- [ ] JSON files valid
- [ ] No hardcoded secrets
- [ ] Tests passing

## Success Metrics
- Error occurrence rate (target: <5%)
- Pattern recurrence (target: 0%)
- Validation pass rate (target: >95%)
```

## Applying Skills

### For Cursor IDE

```bash
# Copy the entire skill folder
cp -r skills/app-quality-*/ ~/.cursor/skills/

# Or just the SKILL.md file
cp skills/app-quality-*/SKILL.md ~/.cursor/skills/
```

### For Custom AI Systems

Include skill content in system prompt:

```bash
cat skills/app-quality-*/SKILL.md >> ai-agent-instructions.txt
```

### For Team Use

Share skills with team:

```bash
# Commit to repo
git add skills/
git commit -m "Add skill v1: JSON and security improvements"
git push
```

## Common Scenarios

### Scenario 1: JSON Errors Everywhere

**Symptoms:** JSON syntax errors in 3+ apps

**Solution:**
```bash
python3 skill_updater.py analyze  # Confirms json_syntax pattern
python3 skill_updater.py generate # Creates skill with JSON validation
```

**Apply:** Add JSON validation to AI agent's generation process

**Result:** JSON errors drop to 0%

### Scenario 2: Security Issues

**Symptoms:** Hardcoded API keys, passwords in code

**Solution:**
```bash
python3 skill_updater.py analyze  # Confirms security_issue pattern
python3 skill_updater.py generate # Creates security skill
```

**Apply:** Add "never hardcode secrets" rule to AI agent

**Result:** Security issues eliminated

### Scenario 3: Missing Tests

**Symptoms:** Apps consistently lack tests

**Solution:**
```bash
python3 skill_updater.py analyze  # Confirms test_failure pattern
python3 skill_updater.py generate # Creates testing skill
```

**Apply:** Add test generation to AI agent workflow

**Result:** All apps include tests

## Troubleshooting

### "No patterns found"

**Cause:** Not enough data

**Fix:** Run more tests (need 2+ occurrences for patterns)

### "Effectiveness is low"

**Cause:** Skill too vague or not applied correctly

**Fix:**
1. Review skill content
2. Make it more specific
3. Add concrete examples
4. Verify skill is actually being used by AI agent

### "Patterns keep recurring"

**Cause:** Skill not specific enough

**Fix:**
1. Add more detailed guidance
2. Include code examples
3. Add validation steps
4. Check if AI agent is reading the skill

## Advanced Tips

### Batch Processing

```bash
# Test all apps in directory
for app in test-apps/*; do
  python3 automate_test.py --evaluate $app --app-id $(basename $app)
done

# Generate comprehensive skill
python3 skill_updater.py generate
```

### Skill Versioning

```bash
# Compare versions
diff skills/SKILL_v1.md skills/SKILL_v2.md

# Rollback if needed
cp skills/SKILL_v1.md /path/to/agent/skills/current_skill.md
```

### CI/CD Integration

```yaml
# .github/workflows/skill-learning.yml
name: Skill Learning
on: [push]
jobs:
  learn:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: python3 automate_test.py --evaluate .
      - name: Generate skills
        run: python3 skill_updater.py generate
      - name: Commit skills
        run: |
          git add skills/
          git commit -m "Auto-update: New skill version"
          git push
```

## Success Metrics

Track these over time:

1. **Error Reduction**: % decrease in errors
2. **Pattern Resolution**: % of patterns fixed
3. **Quality Improvement**: Average score increase
4. **Effectiveness Rate**: % of skills that work

**Example Progress:**
- Before skills: 45/100 avg score
- After v1: 85/100 avg score (+40 points)
- After v2: 95/100 avg score (+10 points)

## Key Takeaways

1. **Collect data first** - Need 3+ tests minimum
2. **Focus on severity** - Critical and high patterns first
3. **Apply incrementally** - One skill at a time
4. **Always measure** - Track effectiveness
5. **Iterate continuously** - Never stop learning

---

**Start learning:** Run tests and generate your first skill!

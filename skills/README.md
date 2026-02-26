# Skills Directory

Auto-generated SKILL.md files for AI agents, learned from validation errors.

## What Are Skills?

Skills are structured improvement guidelines with:
- **YAML frontmatter** (name, description for triggering)
- **Error patterns** to avoid
- **Implementation guidelines** with examples
- **Validation checklists**
- **Success metrics**

Each skill is in its own folder with a `SKILL.md` file.

## How to Generate

```bash
# 1. Run tests (3+ apps)
python3 automate_test.py --evaluate test-apps/app1 --app-id APP001
python3 automate_test.py --evaluate test-apps/app2 --app-id APP002
python3 automate_test.py --evaluate test-apps/app3 --app-id APP003

# 2. Analyze patterns
python3 skill_updater.py analyze

# 3. Generate skill
python3 skill_updater.py generate
# Creates: skills/app-quality-<patterns>/SKILL.md
```

## Skill Structure

```
skills/
└── app-quality-json-security-tests/
    └── SKILL.md
        ├── YAML frontmatter (name, description)
        ├── When to use
        ├── Error patterns with examples
        ├── Implementation guidelines
        ├── Checklists
        └── Success metrics
```

## How to Use

### For Cursor IDE
```bash
cp app-quality-*/SKILL.md ~/.cursor/skills/
```

### For Custom AI
Include the SKILL.md content in your system prompt.

### For Team Use
Share skill folders with your team.

## Measure Effectiveness

```bash
python3 skill_updater.py measure --version v1
```

## Example

See `app-quality-example/SKILL.md` for a sample generated skill.

---

**See [SKILL_UPDATER.md](../SKILL_UPDATER.md) for detailed tips.**

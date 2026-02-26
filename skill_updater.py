#!/usr/bin/env python3
"""
Skill Auto-Updater
Automatically generates and applies skill improvements based on error patterns

This system:
1. Analyzes error patterns from validation runs
2. Generates skill improvement suggestions
3. Creates updated skill files
4. Tracks skill evolution over time
5. Measures improvement effectiveness
"""

import json
import re
from pathlib import Path
from datetime import datetime
from collections import defaultdict

class SkillUpdater:
    """Automatically update AI agent skills based on learned patterns"""
    
    def __init__(self, project_root):
        self.project_root = Path(project_root)
        self.error_db_path = self.project_root / '.dev' / 'comparison' / 'error_database.json'
        self.skill_dir = self.project_root / 'skills'
        self.skill_history_path = self.project_root / '.dev' / 'learning' / 'skill_history.json'
        
        # Ensure directories exist
        self.skill_dir.mkdir(parents=True, exist_ok=True)
        self.skill_history_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Load data
        self.error_db = self.load_error_database()
        self.skill_history = self.load_skill_history()
    
    def load_error_database(self):
        """Load error database"""
        if self.error_db_path.exists():
            with open(self.error_db_path, 'r') as f:
                return json.load(f)
        return {'errors': [], 'patterns': {}}
    
    def load_skill_history(self):
        """Load skill update history"""
        if self.skill_history_path.exists():
            with open(self.skill_history_path, 'r') as f:
                return json.load(f)
        return {
            'updates': [],
            'versions': {},
            'effectiveness': {}
        }
    
    def save_skill_history(self):
        """Save skill history"""
        with open(self.skill_history_path, 'w') as f:
            json.dump(self.skill_history, f, indent=2)
    
    def analyze_error_patterns(self):
        """Analyze error patterns and generate insights"""
        patterns = self.error_db.get('patterns', {})
        
        insights = []
        
        for pattern_id, pattern_data in patterns.items():
            if pattern_data.get('fixed', False):
                continue
            
            if pattern_data['count'] >= 2:
                insight = {
                    'pattern_id': pattern_id,
                    'count': pattern_data['count'],
                    'apps': pattern_data['apps'],
                    'severity': self.calculate_severity(pattern_data['count']),
                    'recommendation': self.generate_recommendation(pattern_id, pattern_data)
                }
                insights.append(insight)
        
        return sorted(insights, key=lambda x: x['count'], reverse=True)
    
    def calculate_severity(self, count):
        """Calculate severity based on occurrence count"""
        if count >= 5:
            return 'critical'
        elif count >= 3:
            return 'high'
        elif count >= 2:
            return 'medium'
        else:
            return 'low'
    
    def generate_recommendation(self, pattern_id, pattern_data):
        """Generate specific recommendation for a pattern"""
        recommendations = {
            'json_syntax': {
                'title': 'JSON Syntax Errors',
                'issue': 'Invalid JSON formatting in configuration files',
                'solution': 'Add JSON validation before processing',
                'prevention': 'Use JSON schema validation and linting',
                'skill_update': 'Always validate JSON files before parsing. Use try-except blocks and provide clear error messages.'
            },
            'missing_file': {
                'title': 'Missing Required Files',
                'issue': 'Expected files not present in application',
                'solution': 'Create file structure validation',
                'prevention': 'Generate all required files upfront',
                'skill_update': 'Always create all required files in the initial generation. Check file structure before validation.'
            },
            'invalid_config': {
                'title': 'Invalid Configuration',
                'issue': 'Configuration files have incorrect structure',
                'solution': 'Use configuration templates',
                'prevention': 'Validate against schemas',
                'skill_update': 'Use validated configuration templates. Always check configuration structure matches expected schema.'
            },
            'dependency_error': {
                'title': 'Dependency Issues',
                'issue': 'Missing or incorrect dependencies',
                'solution': 'Pin dependency versions',
                'prevention': 'Use lock files and version management',
                'skill_update': 'Always specify dependency versions. Include lock files for reproducibility.'
            },
            'security_issue': {
                'title': 'Security Vulnerabilities',
                'issue': 'Hardcoded secrets or security issues',
                'solution': 'Use environment variables',
                'prevention': 'Never hardcode credentials',
                'skill_update': 'Never hardcode secrets, API keys, or passwords. Always use environment variables or secure configuration.'
            },
            'test_failure': {
                'title': 'Test Failures',
                'issue': 'Tests not passing or missing',
                'solution': 'Write comprehensive tests',
                'prevention': 'Test-driven development',
                'skill_update': 'Always include tests for core functionality. Aim for >70% test coverage.'
            }
        }
        
        return recommendations.get(pattern_id, {
            'title': pattern_id.replace('_', ' ').title(),
            'issue': f'Pattern detected {pattern_data["count"]} times',
            'solution': 'Review and fix the underlying cause',
            'prevention': 'Add validation to prevent recurrence',
            'skill_update': f'Learn from this pattern and avoid it in future generations.'
        })
    
    def generate_skill_update(self, insights):
        """Generate skill update content as proper SKILL.md"""
        if not insights:
            return None
        
        version = f"v{len(self.skill_history['updates']) + 1}"
        timestamp = datetime.now().isoformat()
        
        # Generate skill name based on patterns
        pattern_names = [i['pattern_id'].replace('_', '-') for i in insights[:3]]
        skill_name = f"app-quality-{'-'.join(pattern_names)}"
        
        # Generate description for triggering
        pattern_triggers = []
        for insight in insights:
            rec = insight['recommendation']
            pattern_triggers.append(rec['title'].lower())
        
        description = f"Improve application code quality by addressing common patterns: {', '.join(pattern_triggers)}. Use when generating or validating applications to avoid {len(insights)} common error patterns."
        
        # Build YAML frontmatter
        skill_content = f"""---
name: {skill_name}
description: {description}
---

# Application Quality Skill {version}

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## When to Use This Skill

Apply this skill when:
- Generating new applications
- Validating existing code
- Reviewing code quality
- Fixing common errors

This skill addresses {len(insights)} patterns identified across {len(set(app for i in insights for app in i['apps']))} applications.

## Error Patterns to Avoid

"""
        
        for i, insight in enumerate(insights, 1):
            rec = insight['recommendation']
            skill_content += f"""
### {i}. {rec['title']} [{insight['severity'].upper()}]

**Why this matters**: Occurred {insight['count']} times across {len(insight['apps'])} apps

**The Problem**:
{rec['issue']}

**The Solution**:
{rec['solution']}

**How to Prevent**:
{rec['prevention']}

**Implementation**:
```
{rec['skill_update']}
```

**Example**:
"""
            # Add pattern-specific examples
            if insight['pattern_id'] == 'json_syntax':
                skill_content += """
❌ Bad:
```json
{
  "key": "value with unescaped "quotes"
}
```

✅ Good:
```json
{
  "key": "value with escaped \\"quotes\\""
}
```
"""
            elif insight['pattern_id'] == 'security_issue':
                skill_content += """
❌ Bad:
```python
API_KEY = "sk-1234567890abcdef"
```

✅ Good:
```python
import os
API_KEY = os.getenv('API_KEY')
```
"""
            elif insight['pattern_id'] == 'missing_file':
                skill_content += """
❌ Bad: Creating only main.py

✅ Good: Creating all required files:
- main.py
- README.md
- requirements.txt
- config.json
"""
            elif insight['pattern_id'] == 'test_failure':
                skill_content += """
❌ Bad: No tests

✅ Good:
```python
def test_main_function():
    result = main_function()
    assert result is not None
    assert isinstance(result, dict)
```
"""
            
            skill_content += "\n---\n"
        
        skill_content += """
## Implementation Guidelines

When generating applications:

"""
        
        for i, insight in enumerate(insights, 1):
            rec = insight['recommendation']
            skill_content += f"{i}. **{rec['title']}**: {rec['skill_update']}\n"
        
        skill_content += """

## Pre-Generation Checklist

Before starting code generation:
- [ ] Understand all requirements
- [ ] Plan file structure
- [ ] Identify security concerns
- [ ] Plan validation approach

## During Generation

- Validate JSON as you create it
- Use environment variables for secrets
- Create all required files upfront
- Include error handling
- Write tests alongside code

## Post-Generation Validation

- [ ] All required files present
- [ ] JSON files are valid
- [ ] No hardcoded secrets
- [ ] Dependencies specified with versions
- [ ] Tests included and passing
- [ ] Documentation complete
- [ ] Error handling implemented

## Success Metrics

Track improvement by monitoring:
- Error occurrence rate (target: <5%)
- Pattern recurrence (target: 0%)
- Validation pass rate (target: >95%)
- Overall quality scores (target: A grade)

## Common Mistakes to Avoid

"""
        
        for insight in insights:
            rec = insight['recommendation']
            skill_content += f"- **{rec['title']}**: {rec['issue']}\n"
        
        skill_content += f"""

## Version Information

- **Version**: {version}
- **Patterns Addressed**: {len(insights)}
- **Severity**: {sum(1 for i in insights if i['severity'] == 'critical')} critical, {sum(1 for i in insights if i['severity'] == 'high')} high, {sum(1 for i in insights if i['severity'] == 'medium')} medium
- **Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Status**: Active

## Applying This Skill

### For Cursor IDE
```bash
cp SKILL_{version}.md ~/.cursor/skills/
```

### For Custom AI Systems
Include this skill in your system prompt or context.

### For Team Use
Share this skill with your team and integrate into code review processes.

---

**Remember**: These patterns were learned from real errors. Following this skill will help you avoid the same mistakes.
"""
        
        return {
            'version': version,
            'timestamp': timestamp,
            'skill_name': skill_name,
            'content': skill_content,
            'patterns_addressed': [i['pattern_id'] for i in insights],
            'severity_breakdown': {
                'critical': sum(1 for i in insights if i['severity'] == 'critical'),
                'high': sum(1 for i in insights if i['severity'] == 'high'),
                'medium': sum(1 for i in insights if i['severity'] == 'medium'),
                'low': sum(1 for i in insights if i['severity'] == 'low')
            }
        }
    
    def save_skill_update(self, skill_update):
        """Save skill update to file"""
        version = skill_update['version']
        skill_name = skill_update['skill_name']
        
        # Create skill directory
        skill_folder = self.skill_dir / skill_name
        skill_folder.mkdir(parents=True, exist_ok=True)
        
        # Save SKILL.md
        skill_file = skill_folder / 'SKILL.md'
        
        with open(skill_file, 'w') as f:
            f.write(skill_update['content'])
        
        # Update history
        self.skill_history['updates'].append({
            'version': version,
            'skill_name': skill_name,
            'timestamp': skill_update['timestamp'],
            'patterns_addressed': skill_update['patterns_addressed'],
            'severity_breakdown': skill_update['severity_breakdown'],
            'file': str(skill_file)
        })
        
        self.skill_history['versions'][version] = {
            'created': skill_update['timestamp'],
            'skill_name': skill_name,
            'patterns': skill_update['patterns_addressed'],
            'status': 'active'
        }
        
        self.save_skill_history()
        
        print(f"✅ Skill saved to: {skill_file}")
        print(f"📁 Skill folder: {skill_folder}")
        print(f"🏷️  Skill name: {skill_name}")
        return skill_file
    
    def measure_effectiveness(self, version):
        """Measure effectiveness of a skill update"""
        # Compare error rates before and after skill update
        version_data = self.skill_history['versions'].get(version)
        if not version_data:
            return None
        
        patterns = version_data['patterns']
        
        # Check if patterns still occur
        current_patterns = self.error_db.get('patterns', {})
        
        still_occurring = []
        resolved = []
        
        for pattern_id in patterns:
            if pattern_id in current_patterns:
                if current_patterns[pattern_id].get('fixed', False):
                    resolved.append(pattern_id)
                else:
                    still_occurring.append(pattern_id)
            else:
                resolved.append(pattern_id)
        
        effectiveness = {
            'version': version,
            'patterns_addressed': len(patterns),
            'resolved': len(resolved),
            'still_occurring': len(still_occurring),
            'effectiveness_rate': (len(resolved) / len(patterns) * 100) if patterns else 0
        }
        
        self.skill_history['effectiveness'][version] = effectiveness
        self.save_skill_history()
        
        return effectiveness
    
    def get_latest_skill(self):
        """Get the latest skill version"""
        if not self.skill_history['updates']:
            return None
        
        latest = self.skill_history['updates'][-1]
        skill_file = Path(latest['file'])
        
        if skill_file.exists():
            return {
                'version': latest['version'],
                'file': skill_file,
                'content': skill_file.read_text()
            }
        
        return None
    
    def generate_evolution_report(self):
        """Generate a report showing skill evolution over time"""
        if not self.skill_history['updates']:
            return "No skill updates yet."
        
        report = f"""# Skill Evolution Report

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overview

Total Skill Updates: {len(self.skill_history['updates'])}
Total Patterns Addressed: {sum(len(u['patterns_addressed']) for u in self.skill_history['updates'])}

## Update History

"""
        
        for update in self.skill_history['updates']:
            version = update['version']
            effectiveness = self.skill_history['effectiveness'].get(version, {})
            
            report += f"""
### {version}
- **Created**: {update['timestamp'][:10]}
- **Patterns**: {len(update['patterns_addressed'])}
- **Severity**: {update['severity_breakdown']}
- **Effectiveness**: {effectiveness.get('effectiveness_rate', 'Not measured')}%

"""
        
        return report

def main():
    """Command-line interface"""
    import argparse
    
    parser = argparse.ArgumentParser(description='AI Skill Auto-Updater')
    parser.add_argument('command', choices=['analyze', 'generate', 'measure', 'report', 'list'],
                       help='Command to run')
    parser.add_argument('--version', help='Skill version for measure command')
    parser.add_argument('--project-root', default='.',
                       help='Project root directory')
    
    args = parser.parse_args()
    
    updater = SkillUpdater(args.project_root)
    
    if args.command == 'analyze':
        print("\n" + "="*80)
        print("🔍 ANALYZING ERROR PATTERNS")
        print("="*80 + "\n")
        
        insights = updater.analyze_error_patterns()
        
        if not insights:
            print("✅ No error patterns found!")
            return
        
        print(f"Found {len(insights)} patterns:\n")
        
        for insight in insights:
            print(f"📊 {insight['pattern_id']}")
            print(f"   Count: {insight['count']}")
            print(f"   Severity: {insight['severity'].upper()}")
            print(f"   Apps: {', '.join(insight['apps'])}")
            print()
    
    elif args.command == 'generate':
        print("\n" + "="*80)
        print("🚀 GENERATING SKILL UPDATE")
        print("="*80 + "\n")
        
        insights = updater.analyze_error_patterns()
        
        if not insights:
            print("✅ No patterns to address - skills are up to date!")
            return
        
        skill_update = updater.generate_skill_update(insights)
        skill_file = updater.save_skill_update(skill_update)
        
        print(f"\n✅ Generated skill update: {skill_update['version']}")
        print(f"📄 File: {skill_file}")
        print(f"📊 Patterns addressed: {len(insights)}")
        print(f"⚠️  Severity breakdown: {skill_update['severity_breakdown']}")
        print("\n💡 Apply this skill to your AI agent to improve performance!")
    
    elif args.command == 'measure':
        if not args.version:
            print("❌ Please specify --version")
            return
        
        print("\n" + "="*80)
        print(f"📈 MEASURING EFFECTIVENESS: {args.version}")
        print("="*80 + "\n")
        
        effectiveness = updater.measure_effectiveness(args.version)
        
        if not effectiveness:
            print(f"❌ Version {args.version} not found")
            return
        
        print(f"Patterns Addressed: {effectiveness['patterns_addressed']}")
        print(f"Resolved: {effectiveness['resolved']}")
        print(f"Still Occurring: {effectiveness['still_occurring']}")
        print(f"Effectiveness Rate: {effectiveness['effectiveness_rate']:.1f}%")
        
        if effectiveness['effectiveness_rate'] >= 80:
            print("\n✅ Excellent! Skill update is highly effective")
        elif effectiveness['effectiveness_rate'] >= 50:
            print("\n✅ Good! Skill update is moderately effective")
        else:
            print("\n⚠️  Needs improvement - some patterns still occurring")
    
    elif args.command == 'report':
        print("\n" + "="*80)
        print("📊 SKILL EVOLUTION REPORT")
        print("="*80 + "\n")
        
        report = updater.generate_evolution_report()
        print(report)
    
    elif args.command == 'list':
        print("\n" + "="*80)
        print("📚 AVAILABLE SKILLS")
        print("="*80 + "\n")
        
        skill_files = sorted(updater.skill_dir.glob('SKILL_*.md'))
        
        if not skill_files:
            print("No skills generated yet.")
            print("\n💡 Run 'python3 skill_updater.py generate' to create first skill")
            return
        
        for skill_file in skill_files:
            version = skill_file.stem.replace('SKILL_', '')
            version_data = updater.skill_history['versions'].get(version, {})
            
            print(f"📄 {skill_file.name}")
            print(f"   Version: {version}")
            print(f"   Created: {version_data.get('created', 'Unknown')[:10]}")
            print(f"   Patterns: {len(version_data.get('patterns', []))}")
            print(f"   Status: {version_data.get('status', 'unknown')}")
            print()
        
        latest = updater.get_latest_skill()
        if latest:
            print(f"✅ Latest skill: {latest['version']}")

if __name__ == '__main__':
    main()

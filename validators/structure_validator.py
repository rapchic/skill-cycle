"""
Structure Validator
Checks for proper project structure and organization
"""

from pathlib import Path

class StructureValidator:
    """Validates project structure and organization"""
    
    def validate(self, app_path, criteria):
        """
        Validate project structure
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        findings = []
        structure_score = 0
        max_score = 0
        
        # Check for common good practices
        
        # 1. Source code organization
        max_score += 1
        src_dirs = ['src', 'lib', 'app', 'source']
        has_src_dir = any((app_path / d).is_dir() for d in src_dirs)
        
        if has_src_dir:
            structure_score += 1
            findings.append({
                'check': 'Source directory',
                'status': 'pass',
                'message': 'Code organized in dedicated directory'
            })
        else:
            # Check if files are in root (less organized)
            root_code_files = list(app_path.glob('*.py')) + \
                             list(app_path.glob('*.js')) + \
                             list(app_path.glob('*.java'))
            
            if len(root_code_files) > 3:
                findings.append({
                    'check': 'Source directory',
                    'status': 'warning',
                    'message': f'{len(root_code_files)} code files in root',
                    'recommendation': 'Consider organizing code in src/ or lib/ directory'
                })
            else:
                structure_score += 0.5
        
        # 2. Configuration files
        max_score += 1
        config_dirs = ['config', 'conf', 'settings']
        has_config_dir = any((app_path / d).is_dir() for d in config_dirs)
        
        config_files = list(app_path.glob('**/config.*')) + \
                      list(app_path.glob('**/*.config.*')) + \
                      list(app_path.glob('**/settings.*'))
        
        if has_config_dir or config_files:
            structure_score += 1
            findings.append({
                'check': 'Configuration',
                'status': 'pass',
                'message': 'Configuration files present'
            })
        else:
            findings.append({
                'check': 'Configuration',
                'status': 'info',
                'message': 'No configuration files found'
            })
        
        # 3. Documentation directory
        max_score += 1
        docs_dirs = ['docs', 'doc', 'documentation']
        has_docs_dir = any((app_path / d).is_dir() for d in docs_dirs)
        
        if has_docs_dir:
            structure_score += 1
            findings.append({
                'check': 'Documentation directory',
                'status': 'pass'
            })
        else:
            findings.append({
                'check': 'Documentation directory',
                'status': 'missing',
                'recommendation': 'Create docs/ directory for detailed documentation'
            })
        
        # 4. Examples directory
        max_score += 1
        examples_dirs = ['examples', 'example', 'samples', 'demo']
        has_examples = any((app_path / d).is_dir() for d in examples_dirs)
        
        if has_examples:
            structure_score += 1
            findings.append({
                'check': 'Examples directory',
                'status': 'pass'
            })
        else:
            findings.append({
                'check': 'Examples directory',
                'status': 'missing',
                'recommendation': 'Add examples/ directory with usage examples'
            })
        
        # 5. Proper .gitignore
        max_score += 1
        gitignore = app_path / '.gitignore'
        if gitignore.exists():
            try:
                content = gitignore.read_text()
                # Check for common patterns
                has_patterns = any(pattern in content for pattern in [
                    '__pycache__', 'node_modules', '.env', '*.pyc', 'dist', 'build'
                ])
                
                if has_patterns:
                    structure_score += 1
                    findings.append({
                        'check': '.gitignore',
                        'status': 'pass',
                        'message': 'Proper .gitignore with common patterns'
                    })
                else:
                    structure_score += 0.5
                    findings.append({
                        'check': '.gitignore',
                        'status': 'incomplete',
                        'recommendation': 'Add common ignore patterns'
                    })
            except Exception:
                pass
        else:
            findings.append({
                'check': '.gitignore',
                'status': 'missing',
                'recommendation': 'Add .gitignore file'
            })
        
        # 6. No deeply nested directories (max 5 levels)
        max_score += 1
        all_dirs = [d for d in app_path.rglob('*') if d.is_dir()]
        max_depth = max([len(d.relative_to(app_path).parts) for d in all_dirs]) if all_dirs else 0
        
        if max_depth <= 5:
            structure_score += 1
            findings.append({
                'check': 'Directory depth',
                'status': 'pass',
                'max_depth': max_depth
            })
        else:
            findings.append({
                'check': 'Directory depth',
                'status': 'warning',
                'max_depth': max_depth,
                'recommendation': 'Consider flattening directory structure'
            })
        
        # 7. Consistent naming convention
        max_score += 1
        all_files = [f.name for f in app_path.rglob('*') if f.is_file()]
        
        # Check for mixed naming styles
        has_snake_case = any('_' in f for f in all_files)
        has_kebab_case = any('-' in f for f in all_files)
        has_camel_case = any(f[0].isupper() for f in all_files if f)
        
        naming_styles = sum([has_snake_case, has_kebab_case, has_camel_case])
        
        if naming_styles <= 2:  # Allow up to 2 styles (reasonable)
            structure_score += 1
            findings.append({
                'check': 'Naming consistency',
                'status': 'pass'
            })
        else:
            findings.append({
                'check': 'Naming consistency',
                'status': 'warning',
                'message': 'Mixed naming conventions detected',
                'recommendation': 'Use consistent naming style'
            })
        
        percentage = (structure_score / max_score * 100) if max_score > 0 else 0
        passed = percentage >= 60
        
        return {
            'passed': passed,
            'message': f'Structure score: {structure_score}/{max_score} ({percentage:.0f}%)',
            'details': {
                'score': structure_score,
                'max_score': max_score,
                'percentage': round(percentage, 2),
                'findings': findings
            }
        }

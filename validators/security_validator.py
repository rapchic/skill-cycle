"""
Security Validator
Checks for common security issues and best practices
"""

from pathlib import Path
import re

class SecurityValidator:
    """Validates security best practices"""
    
    def validate(self, app_path, criteria):
        """
        Validate security practices
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        issues = []
        warnings = []
        
        # Check for hardcoded secrets
        secret_patterns = [
            (r'password\s*=\s*["\'][^"\']+["\']', 'Hardcoded password'),
            (r'api[_-]?key\s*=\s*["\'][^"\']+["\']', 'Hardcoded API key'),
            (r'secret\s*=\s*["\'][^"\']+["\']', 'Hardcoded secret'),
            (r'token\s*=\s*["\'][^"\']+["\']', 'Hardcoded token'),
        ]
        
        # Check source files
        code_files = list(app_path.glob('**/*.py')) + \
                    list(app_path.glob('**/*.js')) + \
                    list(app_path.glob('**/*.java'))
        
        for code_file in code_files:
            try:
                content = code_file.read_text()
                
                for pattern, issue_type in secret_patterns:
                    if re.search(pattern, content, re.IGNORECASE):
                        issues.append({
                            'file': str(code_file.relative_to(app_path)),
                            'issue': issue_type,
                            'severity': 'high'
                        })
            except Exception:
                pass
        
        # Check for .env file (good practice)
        has_env_file = (app_path / '.env').exists() or \
                      (app_path / '.env.example').exists()
        
        if not has_env_file and code_files:
            warnings.append({
                'issue': 'No .env or .env.example file found',
                'severity': 'low',
                'recommendation': 'Use environment variables for configuration'
            })
        
        # Check for requirements/dependencies file
        has_deps = any([
            (app_path / 'requirements.txt').exists(),
            (app_path / 'package.json').exists(),
            (app_path / 'Gemfile').exists(),
            (app_path / 'pom.xml').exists()
        ])
        
        if not has_deps and code_files:
            warnings.append({
                'issue': 'No dependency file found',
                'severity': 'medium',
                'recommendation': 'Document dependencies for security auditing'
            })
        
        passed = len(issues) == 0
        
        return {
            'passed': passed,
            'message': f'{len(issues)} security issues, {len(warnings)} warnings',
            'details': {
                'issues': issues,
                'warnings': warnings,
                'has_env_file': has_env_file,
                'has_dependencies': has_deps
            }
        }

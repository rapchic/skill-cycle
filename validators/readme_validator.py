"""
README Validator
Checks for presence and quality of README documentation
"""

from pathlib import Path

class ReadmeValidator:
    """Validates README documentation"""
    
    def validate(self, app_path, criteria):
        """
        Validate README file
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        # Check for README files
        readme_files = []
        for readme_name in ['README.md', 'README.txt', 'README', 'readme.md']:
            readme_path = app_path / readme_name
            if readme_path.exists():
                readme_files.append(readme_name)
        
        if not readme_files:
            return {
                'passed': False,
                'message': 'No README file found',
                'details': {}
            }
        
        # Check README content
        readme_path = app_path / readme_files[0]
        try:
            content = readme_path.read_text()
            
            # Basic quality checks
            has_title = any(line.startswith('#') for line in content.split('\n'))
            has_description = len(content) > 100
            has_usage = 'usage' in content.lower() or 'how to' in content.lower()
            
            quality_score = sum([has_title, has_description, has_usage])
            
            return {
                'passed': quality_score >= 2,
                'message': f'README found with quality score {quality_score}/3',
                'details': {
                    'file': readme_files[0],
                    'has_title': has_title,
                    'has_description': has_description,
                    'has_usage': has_usage,
                    'length': len(content)
                }
            }
        except Exception as e:
            return {
                'passed': False,
                'message': f'Error reading README: {str(e)}',
                'details': {}
            }

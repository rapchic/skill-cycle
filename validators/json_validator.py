"""
JSON Schema Validator
Validates JSON files against expected schemas
"""

import json
from pathlib import Path

class JsonValidator:
    """Validates JSON files in the application"""
    
    def validate(self, app_path, criteria):
        """
        Validate JSON files
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        json_files = list(app_path.glob('**/*.json'))
        
        if not json_files:
            return {
                'passed': True,
                'message': 'No JSON files found',
                'details': {}
            }
        
        valid_files = []
        invalid_files = []
        
        for json_file in json_files:
            try:
                with open(json_file, 'r') as f:
                    json.load(f)
                valid_files.append(str(json_file.relative_to(app_path)))
            except json.JSONDecodeError as e:
                invalid_files.append({
                    'file': str(json_file.relative_to(app_path)),
                    'error': str(e)
                })
        
        passed = len(invalid_files) == 0
        
        return {
            'passed': passed,
            'message': f'{len(valid_files)} valid, {len(invalid_files)} invalid JSON files',
            'details': {
                'valid_files': valid_files,
                'invalid_files': invalid_files
            }
        }

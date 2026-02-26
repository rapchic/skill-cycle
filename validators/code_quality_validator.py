"""
Code Quality Validator
Basic code quality checks (file size, line count, etc.)
"""

from pathlib import Path

class CodeQualityValidator:
    """Validates basic code quality metrics"""
    
    def validate(self, app_path, criteria):
        """
        Validate code quality
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        # Find source code files
        code_extensions = ['.py', '.js', '.java', '.go', '.rb', '.php', '.ts']
        code_files = []
        
        for ext in code_extensions:
            code_files.extend(app_path.glob(f'**/*{ext}'))
        
        if not code_files:
            return {
                'passed': True,
                'message': 'No code files found to validate',
                'details': {}
            }
        
        # Analyze code files
        total_lines = 0
        total_size = 0
        large_files = []
        
        for code_file in code_files:
            try:
                size = code_file.stat().st_size
                lines = len(code_file.read_text().split('\n'))
                
                total_size += size
                total_lines += lines
                
                # Flag files over 1000 lines
                if lines > 1000:
                    large_files.append({
                        'file': str(code_file.relative_to(app_path)),
                        'lines': lines
                    })
            except Exception:
                pass
        
        avg_lines = total_lines / len(code_files) if code_files else 0
        
        # Pass if average file size is reasonable
        passed = avg_lines < 500 and len(large_files) < len(code_files) * 0.3
        
        return {
            'passed': passed,
            'message': f'{len(code_files)} code files, avg {int(avg_lines)} lines',
            'details': {
                'total_files': len(code_files),
                'total_lines': total_lines,
                'total_size_kb': round(total_size / 1024, 2),
                'avg_lines_per_file': round(avg_lines, 2),
                'large_files': large_files
            }
        }

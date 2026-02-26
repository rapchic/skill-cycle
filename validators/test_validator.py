"""
Test Validator
Checks for presence and quality of tests
"""

from pathlib import Path

class TestValidator:
    """Validates test coverage and structure"""
    
    def validate(self, app_path, criteria):
        """
        Validate tests
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        findings = []
        test_info = {}
        
        # Common test directory patterns
        test_dirs = [
            'test', 'tests', 'spec', 'specs', '__tests__',
            'test_*', 'tests_*'
        ]
        
        # Find test directories
        found_test_dirs = []
        for pattern in test_dirs:
            found_test_dirs.extend(app_path.glob(f'**/{pattern}'))
        
        # Find test files
        test_file_patterns = [
            '**/test_*.py', '**/test*.py',
            '**/*_test.py', '**/*Test.py',
            '**/*.test.js', '**/*.spec.js',
            '**/*_spec.rb', '**/*Test.java'
        ]
        
        test_files = []
        for pattern in test_file_patterns:
            test_files.extend(app_path.glob(pattern))
        
        # Remove duplicates
        test_files = list(set(test_files))
        
        if not test_files and not found_test_dirs:
            return {
                'passed': False,
                'message': 'No tests found',
                'details': {
                    'has_tests': False,
                    'recommendation': 'Add unit tests to improve code quality'
                }
            }
        
        # Analyze test files
        total_test_lines = 0
        test_functions = 0
        
        for test_file in test_files:
            try:
                content = test_file.read_text()
                lines = content.split('\n')
                total_test_lines += len(lines)
                
                # Count test functions (rough estimate)
                test_functions += content.count('def test_')  # Python
                test_functions += content.count('it(')  # JavaScript
                test_functions += content.count('test(')  # JavaScript
                test_functions += content.count('describe(')  # JavaScript
                test_functions += content.count('@Test')  # Java
            except Exception:
                pass
        
        # Count source code files for comparison
        source_files = list(app_path.glob('**/*.py')) + \
                      list(app_path.glob('**/*.js')) + \
                      list(app_path.glob('**/*.java')) + \
                      list(app_path.glob('**/*.rb'))
        
        # Exclude test files from source count
        source_files = [f for f in source_files if f not in test_files]
        
        # Calculate test ratio
        if source_files:
            test_ratio = len(test_files) / len(source_files)
        else:
            test_ratio = 0
        
        test_info = {
            'test_files': len(test_files),
            'test_directories': len(found_test_dirs),
            'test_functions': test_functions,
            'total_test_lines': total_test_lines,
            'source_files': len(source_files),
            'test_ratio': round(test_ratio, 2)
        }
        
        findings.append({
            'check': 'Test files',
            'status': 'found',
            'count': len(test_files)
        })
        
        if found_test_dirs:
            findings.append({
                'check': 'Test directories',
                'status': 'found',
                'directories': [str(d.relative_to(app_path)) for d in found_test_dirs[:5]]
            })
        
        findings.append({
            'check': 'Test functions',
            'status': 'found' if test_functions > 0 else 'none',
            'count': test_functions
        })
        
        # Quality assessment
        if test_ratio < 0.3:
            findings.append({
                'check': 'Test coverage',
                'status': 'low',
                'ratio': f'{test_ratio:.0%}',
                'recommendation': 'Add more tests (aim for 1:1 test-to-source ratio)'
            })
        elif test_ratio < 0.7:
            findings.append({
                'check': 'Test coverage',
                'status': 'moderate',
                'ratio': f'{test_ratio:.0%}',
                'recommendation': 'Good test coverage, consider adding more'
            })
        else:
            findings.append({
                'check': 'Test coverage',
                'status': 'good',
                'ratio': f'{test_ratio:.0%}'
            })
        
        # Check for test configuration files
        test_configs = [
            'pytest.ini', '.pytest.ini', 'setup.cfg',  # Python
            'jest.config.js', 'jest.config.json',  # JavaScript
            '.rspec', 'spec_helper.rb'  # Ruby
        ]
        
        found_configs = [c for c in test_configs if (app_path / c).exists()]
        if found_configs:
            findings.append({
                'check': 'Test configuration',
                'status': 'found',
                'files': found_configs
            })
        
        # Pass if we have reasonable test coverage
        passed = test_ratio >= 0.3 and test_functions > 0
        
        return {
            'passed': passed,
            'message': f'{len(test_files)} test files, {test_functions} test functions, {test_ratio:.0%} coverage',
            'details': {
                'has_tests': True,
                'test_info': test_info,
                'findings': findings
            }
        }

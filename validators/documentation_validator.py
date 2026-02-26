"""
Documentation Validator
Checks for comprehensive documentation
"""

from pathlib import Path

class DocumentationValidator:
    """Validates documentation completeness"""
    
    def validate(self, app_path, criteria):
        """
        Validate documentation
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        doc_score = 0
        max_score = 0
        findings = []
        
        # Check for README (required)
        max_score += 3
        readme_files = [f for f in ['README.md', 'README.txt', 'README'] 
                       if (app_path / f).exists()]
        
        if readme_files:
            doc_score += 3
            findings.append({
                'check': 'README file',
                'status': 'pass',
                'file': readme_files[0]
            })
            
            # Check README content quality
            readme_content = (app_path / readme_files[0]).read_text()
            
            # Check for key sections
            sections = {
                'Installation': any(word in readme_content.lower() 
                                  for word in ['install', 'setup', 'getting started']),
                'Usage': any(word in readme_content.lower() 
                           for word in ['usage', 'how to use', 'examples']),
                'API/Features': any(word in readme_content.lower() 
                                  for word in ['api', 'features', 'functionality']),
                'Contributing': 'contribut' in readme_content.lower(),
                'License': 'license' in readme_content.lower()
            }
            
            for section, present in sections.items():
                max_score += 1
                if present:
                    doc_score += 1
                    findings.append({
                        'check': f'README section: {section}',
                        'status': 'pass'
                    })
                else:
                    findings.append({
                        'check': f'README section: {section}',
                        'status': 'missing',
                        'recommendation': f'Add {section} section to README'
                    })
        else:
            findings.append({
                'check': 'README file',
                'status': 'fail',
                'recommendation': 'Add a README file'
            })
        
        # Check for CHANGELOG
        max_score += 1
        if any((app_path / f).exists() for f in ['CHANGELOG.md', 'CHANGELOG', 'HISTORY.md']):
            doc_score += 1
            findings.append({
                'check': 'CHANGELOG',
                'status': 'pass'
            })
        else:
            findings.append({
                'check': 'CHANGELOG',
                'status': 'missing',
                'recommendation': 'Add CHANGELOG to track version history'
            })
        
        # Check for LICENSE
        max_score += 1
        if any((app_path / f).exists() for f in ['LICENSE', 'LICENSE.md', 'LICENSE.txt']):
            doc_score += 1
            findings.append({
                'check': 'LICENSE',
                'status': 'pass'
            })
        else:
            findings.append({
                'check': 'LICENSE',
                'status': 'missing',
                'recommendation': 'Add LICENSE file'
            })
        
        # Check for API documentation
        max_score += 1
        api_docs = list(app_path.glob('**/API.md')) + \
                  list(app_path.glob('**/api.md')) + \
                  list(app_path.glob('docs/**/*.md'))
        
        if api_docs:
            doc_score += 1
            findings.append({
                'check': 'API documentation',
                'status': 'pass',
                'files': [str(f.relative_to(app_path)) for f in api_docs[:3]]
            })
        else:
            findings.append({
                'check': 'API documentation',
                'status': 'missing',
                'recommendation': 'Add API documentation'
            })
        
        # Check for inline code comments
        max_score += 1
        code_files = list(app_path.glob('**/*.py')) + \
                    list(app_path.glob('**/*.js')) + \
                    list(app_path.glob('**/*.java'))
        
        if code_files:
            commented_files = 0
            for code_file in code_files[:10]:  # Sample first 10 files
                try:
                    content = code_file.read_text()
                    lines = content.split('\n')
                    comment_lines = sum(1 for line in lines 
                                      if line.strip().startswith(('#', '//', '/*', '*', '"""', "'''")))
                    
                    if comment_lines > len(lines) * 0.1:  # At least 10% comments
                        commented_files += 1
                except Exception:
                    pass
            
            if commented_files > len(code_files[:10]) * 0.5:
                doc_score += 1
                findings.append({
                    'check': 'Code comments',
                    'status': 'pass',
                    'details': f'{commented_files}/{len(code_files[:10])} files well-commented'
                })
            else:
                findings.append({
                    'check': 'Code comments',
                    'status': 'insufficient',
                    'recommendation': 'Add more inline code comments'
                })
        
        percentage = (doc_score / max_score * 100) if max_score > 0 else 0
        passed = percentage >= 60  # Pass if 60% or more
        
        return {
            'passed': passed,
            'message': f'Documentation score: {doc_score}/{max_score} ({percentage:.0f}%)',
            'details': {
                'score': doc_score,
                'max_score': max_score,
                'percentage': round(percentage, 2),
                'findings': findings
            }
        }

"""
Dependency Validator
Checks dependency management and version specifications
"""

from pathlib import Path
import json
import re

class DependencyValidator:
    """Validates dependency management"""
    
    def validate(self, app_path, criteria):
        """
        Validate dependency management
        
        Args:
            app_path: Path to the application
            criteria: Dictionary with requirements and expected_files
            
        Returns:
            Dictionary with validation results
        """
        app_path = Path(app_path)
        
        findings = []
        has_deps = False
        deps_info = {}
        
        # Check Python dependencies (requirements.txt)
        requirements_file = app_path / 'requirements.txt'
        if requirements_file.exists():
            has_deps = True
            try:
                content = requirements_file.read_text()
                lines = [line.strip() for line in content.split('\n') 
                        if line.strip() and not line.startswith('#')]
                
                pinned = sum(1 for line in lines if '==' in line)
                unpinned = len(lines) - pinned
                
                deps_info['python'] = {
                    'file': 'requirements.txt',
                    'total_deps': len(lines),
                    'pinned': pinned,
                    'unpinned': unpinned
                }
                
                findings.append({
                    'language': 'Python',
                    'status': 'found',
                    'details': f'{len(lines)} dependencies, {pinned} pinned'
                })
                
                if unpinned > 0:
                    findings.append({
                        'language': 'Python',
                        'status': 'warning',
                        'message': f'{unpinned} dependencies without version pins',
                        'recommendation': 'Pin dependency versions for reproducibility'
                    })
            except Exception as e:
                findings.append({
                    'language': 'Python',
                    'status': 'error',
                    'message': f'Error reading requirements.txt: {str(e)}'
                })
        
        # Check Node.js dependencies (package.json)
        package_file = app_path / 'package.json'
        if package_file.exists():
            has_deps = True
            try:
                with open(package_file, 'r') as f:
                    package_data = json.load(f)
                
                dependencies = package_data.get('dependencies', {})
                dev_dependencies = package_data.get('devDependencies', {})
                
                total = len(dependencies) + len(dev_dependencies)
                
                # Check for lock file
                has_lock = (app_path / 'package-lock.json').exists() or \
                          (app_path / 'yarn.lock').exists()
                
                deps_info['nodejs'] = {
                    'file': 'package.json',
                    'dependencies': len(dependencies),
                    'devDependencies': len(dev_dependencies),
                    'has_lock_file': has_lock
                }
                
                findings.append({
                    'language': 'Node.js',
                    'status': 'found',
                    'details': f'{total} dependencies ({len(dependencies)} prod, {len(dev_dependencies)} dev)'
                })
                
                if not has_lock:
                    findings.append({
                        'language': 'Node.js',
                        'status': 'warning',
                        'message': 'No lock file found',
                        'recommendation': 'Commit package-lock.json or yarn.lock'
                    })
            except Exception as e:
                findings.append({
                    'language': 'Node.js',
                    'status': 'error',
                    'message': f'Error reading package.json: {str(e)}'
                })
        
        # Check Ruby dependencies (Gemfile)
        gemfile = app_path / 'Gemfile'
        if gemfile.exists():
            has_deps = True
            try:
                content = gemfile.read_text()
                gem_lines = [line for line in content.split('\n') 
                           if line.strip().startswith('gem ')]
                
                has_lock = (app_path / 'Gemfile.lock').exists()
                
                deps_info['ruby'] = {
                    'file': 'Gemfile',
                    'gems': len(gem_lines),
                    'has_lock_file': has_lock
                }
                
                findings.append({
                    'language': 'Ruby',
                    'status': 'found',
                    'details': f'{len(gem_lines)} gems'
                })
                
                if not has_lock:
                    findings.append({
                        'language': 'Ruby',
                        'status': 'warning',
                        'message': 'No Gemfile.lock found',
                        'recommendation': 'Commit Gemfile.lock'
                    })
            except Exception as e:
                findings.append({
                    'language': 'Ruby',
                    'status': 'error',
                    'message': f'Error reading Gemfile: {str(e)}'
                })
        
        # Check Java dependencies (pom.xml)
        pom_file = app_path / 'pom.xml'
        if pom_file.exists():
            has_deps = True
            try:
                content = pom_file.read_text()
                dependencies = content.count('<dependency>')
                
                deps_info['java'] = {
                    'file': 'pom.xml',
                    'dependencies': dependencies
                }
                
                findings.append({
                    'language': 'Java',
                    'status': 'found',
                    'details': f'{dependencies} dependencies'
                })
            except Exception as e:
                findings.append({
                    'language': 'Java',
                    'status': 'error',
                    'message': f'Error reading pom.xml: {str(e)}'
                })
        
        # Overall assessment
        if not has_deps:
            # Check if there are any code files
            code_files = list(app_path.glob('**/*.py')) + \
                        list(app_path.glob('**/*.js')) + \
                        list(app_path.glob('**/*.rb')) + \
                        list(app_path.glob('**/*.java'))
            
            if code_files:
                passed = False
                message = 'No dependency file found'
                findings.append({
                    'status': 'fail',
                    'message': 'No dependency management file found',
                    'recommendation': 'Add requirements.txt, package.json, Gemfile, or pom.xml'
                })
            else:
                passed = True
                message = 'No code files requiring dependencies'
        else:
            passed = True
            message = f'Dependencies managed for {len(deps_info)} language(s)'
        
        return {
            'passed': passed,
            'message': message,
            'details': {
                'has_dependencies': has_deps,
                'dependencies_info': deps_info,
                'findings': findings
            }
        }

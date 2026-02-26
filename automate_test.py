#!/usr/bin/env python3
"""
Automated Application Benchmarking Framework
Generic framework for testing and validating applications

Features:
- Pluggable validators
- Customizable scoring
- Error learning
- Requirements tracking
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from datetime import datetime

# Import validators
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'validators'))

class BenchmarkAutomation:
    def __init__(self, work_dir=None):
        self.script_dir = Path(__file__).parent
        self.work_dir = Path(work_dir) if work_dir else Path.cwd() / 'benchmark-work'
        self.results_dir = self.script_dir / 'results'
        self.results_dir.mkdir(exist_ok=True)
        
        # Load validators
        self.validators = self.load_validators()
        
    def load_validators(self):
        """Load available validators"""
        validators = {}
        validators_dir = self.script_dir / 'validators'
        
        if validators_dir.exists():
            for validator_file in validators_dir.glob('*_validator.py'):
                validator_name = validator_file.stem.replace('_validator', '')
                try:
                    # Dynamically import validator
                    module_name = validator_file.stem
                    exec(f"from {module_name} import {validator_name.title()}Validator")
                    validator_class = eval(f"{validator_name.title()}Validator")
                    validators[validator_name] = validator_class()
                except Exception as e:
                    print(f"⚠️  Could not load validator {validator_name}: {e}")
        
        return validators
    
    def check_file_structure(self, app_path, expected_files):
        """Check if expected files exist"""
        print(f"\n📁 Checking file structure...")
        
        results = {}
        for file_path in expected_files:
            full_path = app_path / file_path
            exists = full_path.exists()
            results[file_path] = exists
            
            status = "✅" if exists else "❌"
            print(f"{status} {file_path}")
        
        return results
    
    def run_custom_validators(self, app_path, criteria):
        """Run custom validators based on criteria"""
        print(f"\n🔍 Running custom validators...")
        
        validation_results = {}
        
        for validator_name, validator in self.validators.items():
            try:
                result = validator.validate(app_path, criteria)
                validation_results[validator_name] = result
                
                status = "✅" if result.get('passed', False) else "❌"
                print(f"{status} {validator_name}: {result.get('message', 'No message')}")
            except Exception as e:
                print(f"⚠️  Validator {validator_name} failed: {e}")
                validation_results[validator_name] = {
                    'passed': False,
                    'error': str(e)
                }
        
        return validation_results
    
    def calculate_score(self, file_structure, validation_results):
        """Calculate overall quality score"""
        score = 0
        max_score = 0
        
        # File structure (40 points)
        if file_structure:
            total_files = len(file_structure)
            present_files = sum(1 for exists in file_structure.values() if exists)
            score += (present_files / total_files) * 40
            max_score += 40
        
        # Custom validators (60 points total, split evenly)
        if validation_results:
            points_per_validator = 60 / len(validation_results)
            for result in validation_results.values():
                if result.get('passed', False):
                    score += points_per_validator
            max_score += 60
        
        percentage = (score / max_score) * 100 if max_score > 0 else 0
        
        return {
            'total_score': round(score, 2),
            'max_score': max_score,
            'percentage': round(percentage, 2),
            'grade': self._get_grade(percentage)
        }
    
    def _get_grade(self, percentage):
        """Convert percentage to grade"""
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'
    
    def save_results(self, app_id, results):
        """Save test results to JSON"""
        timestamp = datetime.now().isoformat()
        results['timestamp'] = timestamp
        results['app_id'] = app_id
        
        result_file = self.results_dir / f'{app_id}_result.json'
        with open(result_file, 'w') as f:
            json.dump(results, f, indent=2)
        
        print(f"\n💾 Results saved to: {result_file}")
    
    def evaluate_app(self, app_path, app_id=None, requirements=None):
        """Evaluate an application"""
        app_path = Path(app_path)
        
        if not app_path.exists():
            print(f"❌ App path not found: {app_path}")
            return
        
        # Generate app_id if not provided
        if not app_id:
            app_id = f"EVAL_{app_path.name.upper()}"
        
        print(f"\n{'='*80}")
        print(f"🔍 Evaluating application: {app_path.name}")
        print(f"{'='*80}\n")
        
        # Parse requirements
        requirements_list = []
        expected_files_from_criteria = []
        
        if requirements:
            # Check if requirements is a file path
            requirements_path = Path(requirements)
            if requirements_path.exists() and requirements_path.suffix == '.json':
                # Load from criteria file
                print(f"📄 Loading requirements from: {requirements_path}\n")
                try:
                    with open(requirements_path, 'r') as f:
                        criteria = json.load(f)
                        requirements_list = criteria.get('requirements', [])
                        expected_files_from_criteria = criteria.get('expected_files', [])
                        if requirements_list:
                            print(f"📋 Requirements ({len(requirements_list)}):")
                            for req in requirements_list:
                                print(f"   • {req}")
                            print()
                except Exception as e:
                    print(f"⚠️  Could not load criteria file: {e}")
                    requirements_list = [r.strip() for r in requirements.split(',')]
            else:
                # Parse as comma-separated string
                requirements_list = [r.strip() for r in requirements.split(',')]
                print(f"📋 Requirements: {', '.join(requirements_list)}\n")
        
        # Determine expected files
        expected_files = expected_files_from_criteria if expected_files_from_criteria else []
        
        # Auto-detect if not provided
        if not expected_files:
            expected_files = self.auto_detect_files(app_path)
        
        # Check file structure
        file_structure = self.check_file_structure(app_path, expected_files)
        
        # Run custom validators
        criteria = {
            'requirements': requirements_list,
            'expected_files': expected_files
        }
        validation_results = self.run_custom_validators(app_path, criteria)
        
        # Calculate score
        score = self.calculate_score(file_structure, validation_results)
        
        # Compile results
        results = {
            'app_id': app_id,
            'name': app_path.name,
            'app_path': str(app_path),
            'requirements': requirements_list,
            'file_structure': file_structure,
            'validation_results': validation_results,
            'score': score
        }
        
        # Save results
        self.save_results(app_id, results)
        
        # Print summary
        print(f"\n{'='*80}")
        print(f"📊 EVALUATION SUMMARY - {app_id}")
        print(f"{'='*80}")
        print(f"App: {app_path.name}")
        if requirements_list:
            print(f"Requirements: {', '.join(requirements_list)}")
        print(f"Score: {score['total_score']}/{score['max_score']} ({score['percentage']}%)")
        print(f"Grade: {score['grade']}")
        print(f"{'='*80}\n")
        
        return results
    
    def auto_detect_files(self, app_path):
        """Auto-detect expected files based on common patterns"""
        expected = []
        
        # Common config files
        for config_file in ['config.json', 'package.json', 'requirements.txt', 'setup.py']:
            if (app_path / config_file).exists():
                expected.append(config_file)
        
        # Common source files
        for src_file in ['main.py', 'app.py', 'index.js', 'main.js']:
            if (app_path / src_file).exists():
                expected.append(src_file)
        
        # README
        for readme in ['README.md', 'README.txt', 'README']:
            if (app_path / readme).exists():
                expected.append(readme)
                break
        
        return expected if expected else ['*']

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Automated Application Benchmarking')
    parser.add_argument('app_id', nargs='?', help='App ID to test (e.g., APP001)')
    parser.add_argument('--work-dir', default=None, 
                       help='Working directory path')
    parser.add_argument('--evaluate', type=str, metavar='PATH',
                       help='Evaluate an existing app at the given path')
    parser.add_argument('--app-id', type=str,
                       help='App ID to use for evaluation')
    parser.add_argument('--requirements', type=str,
                       help='Comma-separated requirements OR path to criteria JSON file')
    
    args = parser.parse_args()
    
    automation = BenchmarkAutomation(work_dir=args.work_dir)
    
    # Evaluate existing app mode
    if args.evaluate:
        # Convert relative path to absolute if needed
        eval_path = Path(args.evaluate)
        if not eval_path.is_absolute():
            eval_path = Path(__file__).parent / eval_path
        
        automation.evaluate_app(
            app_path=eval_path,
            app_id=args.app_id,
            requirements=args.requirements
        )
    else:
        parser.print_help()
        print("\n❌ Error: Please provide --evaluate PATH")
        sys.exit(1)

if __name__ == '__main__':
    main()

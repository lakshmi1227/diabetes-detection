"""
Main Medical Decision Support System
"""
import json
import os
from datetime import datetime
from fuzzy_system import FuzzySystem, MedicalExpertSystem

class MedicalDSS:
    """Medical Decision Support System Main Class"""
    
    def __init__(self):
        self.fuzzy_system = FuzzySystem()
        self.expert_system = MedicalExpertSystem()
    
    def validate_input(self, value, min_val, max_val, param_name):
        """Validate input parameters"""
        if value < min_val or value > max_val:
            raise ValueError(
                f"{param_name} must be between {min_val} and {max_val}. Got {value}"
            )
        return True
    
    def get_patient_input(self):
        """Get patient data from user"""
        print("\n" + "="*60)
        print("ENTER PATIENT INFORMATION")
        print("="*60)
        
        patient_data = {}
        
        try:
            # Get patient ID
            patient_id = input("\nEnter Patient ID: ").strip()
            patient_data['id'] = patient_id
            
            # Ask which diagnoses to perform
            print("\nSelect diagnoses to perform:")
            print("1. Diabetes only")
            print("2. Hypertension only")
            print("3. Both")
            choice = input("Enter choice (1-3): ").strip()
            
            # Get diabetes data if selected
            if choice in ['1', '3']:
                print("\n--- DIABETES SCREENING ---")
                blood_sugar = float(input("Fasting Blood Sugar (mg/dL): "))
                self.validate_input(blood_sugar, 70, 300, "Blood sugar")
                patient_data['blood_sugar'] = blood_sugar
            
            # Get hypertension data if selected
            if choice in ['2', '3']:
                print("\n--- HYPERTENSION SCREENING ---")
                bp_systolic = float(input("Systolic BP (mmHg): "))
                self.validate_input(bp_systolic, 90, 200, "Systolic BP")
                patient_data['bp_systolic'] = bp_systolic
                
                bp_diastolic = float(input("Diastolic BP (mmHg): "))
                self.validate_input(bp_diastolic, 60, 120, "Diastolic BP")
                patient_data['bp_diastolic'] = bp_diastolic
            
            # BMI is needed for any diagnosis
            if choice in ['1', '2', '3']:
                bmi = float(input("\nBMI (kg/m²): "))
                self.validate_input(bmi, 15, 40, "BMI")
                patient_data['bmi'] = bmi
            
            return patient_data
            
        except ValueError as e:
            print(f"\n❌ Input Error: {e}")
            return None
        except KeyboardInterrupt:
            print("\n\n👋 Input cancelled.")
            return None
    
    def run_diagnosis(self, patient_data):
        """Run diagnosis on patient data"""
        print("\n" + "="*60)
        print("RUNNING FUZZY LOGIC DIAGNOSIS")
        print("="*60)
        
        results = []
        
        # Diabetes diagnosis
        if 'blood_sugar' in patient_data and 'bmi' in patient_data:
            print("\n🔍 Analyzing Diabetes Risk...")
            diabetes_result = self.fuzzy_system.diagnose_diabetes(
                patient_data['blood_sugar'],
                patient_data['bmi']
            )
            results.append(diabetes_result)
        
        # Hypertension diagnosis
        if all(key in patient_data for key in ['bp_systolic', 'bp_diastolic', 'bmi']):
            print("🔍 Analyzing Hypertension Risk...")
            hypertension_result = self.fuzzy_system.diagnose_hypertension(
                patient_data['bp_systolic'],
                patient_data['bp_diastolic'],
                patient_data['bmi']
            )
            results.append(hypertension_result)
        
        if not results:
            print("❌ No diagnosis could be performed with the provided data.")
            return None
        
        # Display results
        self.display_results(results, patient_data)
        
        return results
    
    def display_results(self, results, patient_data):
        """Display diagnosis results"""
        print("\n" + "="*60)
        print("📋 DIAGNOSIS RESULTS")
        print("="*60)
        
        print(f"\nPatient ID: {patient_data.get('id', 'N/A')}")
        print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        for result in results:
            if result['disease'] == 'Diabetes':
                recommendations = self.expert_system.get_diabetes_recommendations(result)
            else:
                recommendations = self.expert_system.get_hypertension_recommendations(result)
            
            self.expert_system.print_detailed_report(result, recommendations)
    
    def run_sample_cases(self):
        """Run predefined sample cases"""
        sample_cases = [
            {
                'id': 'CASE_HIGH_RISK',
                'description': 'High Risk Patient',
                'data': {'blood_sugar': 250, 'bp_systolic': 165, 'bp_diastolic': 105, 'bmi': 34}
            },
            {
                'id': 'CASE_MODERATE_RISK',
                'description': 'Moderate Risk Patient',
                'data': {'blood_sugar': 145, 'bp_systolic': 138, 'bp_diastolic': 88, 'bmi': 28}
            },
            {
                'id': 'CASE_LOW_RISK',
                'description': 'Low Risk Patient',
                'data': {'blood_sugar': 92, 'bp_systolic': 118, 'bp_diastolic': 76, 'bmi': 22}
            }
        ]
        
        print("\n" + "="*60)
        print("🧪 RUNNING SAMPLE CASES")
        print("="*60)
        
        for i, case in enumerate(sample_cases, 1):
            print(f"\n{'='*60}")
            print(f"CASE {i}: {case['description']}")
            print(f"{'='*60}")
            
            self.run_diagnosis(case['data'])
        
        print("\n" + "="*60)
        print("✅ All sample cases completed!")
        print("="*60)
    
    def save_results(self, patient_data, results):
        """Save diagnosis results to file"""
        if not results:
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"diagnosis_{patient_data.get('id', 'unknown')}_{timestamp}.json"
        
        # Create output directory
        os.makedirs("output", exist_ok=True)
        
        filepath = os.path.join("output", filename)
        
        save_data = {
            'patient': patient_data,
            'timestamp': timestamp,
            'diagnoses': results
        }
        
        with open(filepath, 'w') as f:
            json.dump(save_data, f, indent=2)
        
        print(f"\n💾 Results saved to: {filepath}")
        return filepath
    
    def main_menu(self):
        """Display main menu"""
        while True:
            print("\n" + "="*60)
            print("🏥 FUZZY LOGIC MEDICAL DECISION SUPPORT SYSTEM")
            print("="*60)
            print("\nMAIN MENU:")
            print("1. 📝 Enter new patient data")
            print("2. 🧪 Run sample cases")
            print("3. 📂 Load patient data from file")
            print("4. ❌ Exit")
            print("-"*60)
            
            choice = input("\nSelect option (1-4): ").strip()
            
            if choice == '1':
                patient_data = self.get_patient_input()
                if patient_data:
                    results = self.run_diagnosis(patient_data)
                    if results:
                        save = input("\n💾 Save results to file? (y/n): ").lower()
                        if save == 'y':
                            self.save_results(patient_data, results)
            
            elif choice == '2':
                self.run_sample_cases()
            
            elif choice == '3':
                filename = input("Enter JSON filename: ").strip()
                try:
                    with open(filename, 'r') as f:
                        data = json.load(f)
                    
                    if 'sample_patients' in data:
                        print(f"\n📊 Found {len(data['sample_patients'])} patients")
                        for patient in data['sample_patients']:
                            print(f"\nProcessing {patient['name']}...")
                            self.run_diagnosis(patient)
                    else:
                        print("⚠️ Invalid file format. Expected 'sample_patients' array.")
                
                except FileNotFoundError:
                    print(f"❌ File '{filename}' not found.")
                except json.JSONDecodeError:
                    print(f"❌ Invalid JSON in file '{filename}'.")
            
            elif choice == '4':
                print("\n👋 Thank you for using the Medical Decision Support System!")
                break
            
            else:
                print("❌ Invalid choice. Please select 1-4.")


def main():
    """Main function"""
    print("\n" + "="*60)
    print("🚀 INITIALIZING MEDICAL DECISION SUPPORT SYSTEM")
    print("="*60)
    
    system = MedicalDSS()
    
    # Check for dependencies
    try:
        import numpy as np
        print("✅ NumPy loaded successfully")
    except ImportError:
        print("❌ ERROR: NumPy is not installed!")
        print("Please install it using: pip install numpy")
        return
    
    print("\n✅ System ready!")
    print("💡 This system uses fuzzy logic to handle uncertainty in medical diagnosis")
    
    system.main_menu()


if __name__ == "__main__":
    main()
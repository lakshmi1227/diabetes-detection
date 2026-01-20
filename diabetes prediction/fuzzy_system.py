"""
Simple Fuzzy Logic Medical Diagnosis System
Implemented from scratch without scikit-fuzzy
"""
import numpy as np

class FuzzySystem:
    """Fuzzy logic system implemented from scratch"""
    
    @staticmethod
    def triangular_mf(x, a, b, c):
        """
        Triangular membership function
        a: left foot, b: peak, c: right foot
        """
        if x <= a:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return (c - x) / (c - b)
        else:
            return 0.0
    
    @staticmethod
    def trapezoidal_mf(x, a, b, c, d):
        """
        Trapezoidal membership function
        a: left foot, b: left shoulder, c: right shoulder, d: right foot
        """
        if x <= a:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return 1.0
        elif c < x <= d:
            return (d - x) / (d - c)
        else:
            return 0.0
    
    @staticmethod
    def fuzzify_blood_sugar(value):
        """Fuzzify blood sugar level"""
        membership = {
            'low': FuzzySystem.triangular_mf(value, 70, 70, 100),
            'normal': FuzzySystem.triangular_mf(value, 90, 100, 126),
            'high': FuzzySystem.triangular_mf(value, 110, 140, 170),
            'very_high': FuzzySystem.triangular_mf(value, 150, 200, 300)
        }
        return membership
    
    @staticmethod
    def fuzzify_bp_systolic(value):
        """Fuzzify systolic blood pressure"""
        membership = {
            'low': FuzzySystem.triangular_mf(value, 90, 90, 110),
            'normal': FuzzySystem.triangular_mf(value, 100, 120, 129),
            'high': FuzzySystem.triangular_mf(value, 120, 140, 159),
            'very_high': FuzzySystem.triangular_mf(value, 140, 180, 200)
        }
        return membership
    
    @staticmethod
    def fuzzify_bp_diastolic(value):
        """Fuzzify diastolic blood pressure"""
        membership = {
            'low': FuzzySystem.triangular_mf(value, 60, 60, 70),
            'normal': FuzzySystem.triangular_mf(value, 65, 80, 84),
            'high': FuzzySystem.triangular_mf(value, 80, 90, 99),
            'very_high': FuzzySystem.triangular_mf(value, 95, 110, 120)
        }
        return membership
    
    @staticmethod
    def fuzzify_bmi(value):
        """Fuzzify BMI"""
        membership = {
            'underweight': FuzzySystem.triangular_mf(value, 15, 15, 18.5),
            'normal': FuzzySystem.triangular_mf(value, 18, 21.5, 25),
            'overweight': FuzzySystem.triangular_mf(value, 23, 27.5, 30),
            'obese': FuzzySystem.triangular_mf(value, 27, 32.5, 40)
        }
        return membership
    
    @staticmethod
    def apply_diabetes_rules(blood_sugar_fuzzy, bmi_fuzzy):
        """
        Apply fuzzy rules for diabetes diagnosis
        Returns: fuzzy risk level
        """
        # Rule 1: IF blood_sugar is very_high THEN risk is very_high
        rule1 = blood_sugar_fuzzy['very_high']
        
        # Rule 2: IF blood_sugar is high AND bmi is obese THEN risk is very_high
        rule2 = min(blood_sugar_fuzzy['high'], bmi_fuzzy['obese'])
        
        # Rule 3: IF blood_sugar is high AND bmi is overweight THEN risk is high
        rule3 = min(blood_sugar_fuzzy['high'], bmi_fuzzy['overweight'])
        
        # Rule 4: IF blood_sugar is high AND bmi is normal THEN risk is medium
        rule4 = min(blood_sugar_fuzzy['high'], bmi_fuzzy['normal'])
        
        # Rule 5: IF blood_sugar is normal AND bmi is normal THEN risk is low
        rule5 = min(blood_sugar_fuzzy['normal'], bmi_fuzzy['normal'])
        
        # Combine rules
        risk_levels = {
            'very_high': max(rule1, rule2),
            'high': rule3,
            'medium': rule4,
            'low': rule5
        }
        
        return risk_levels
    
    @staticmethod
    def apply_hypertension_rules(bp_systolic_fuzzy, bp_diastolic_fuzzy, bmi_fuzzy):
        """
        Apply fuzzy rules for hypertension diagnosis
        Returns: fuzzy risk level
        """
        # Rule 1: IF bp_systolic is very_high THEN risk is very_high
        rule1 = bp_systolic_fuzzy['very_high']
        
        # Rule 2: IF bp_diastolic is very_high THEN risk is very_high
        rule2 = bp_diastolic_fuzzy['very_high']
        
        # Rule 3: IF (bp_systolic is high OR bp_diastolic is high) AND bmi is obese THEN risk is very_high
        rule3 = min(max(bp_systolic_fuzzy['high'], bp_diastolic_fuzzy['high']), 
                   bmi_fuzzy['obese'])
        
        # Rule 4: IF bp_systolic is high AND bmi is overweight THEN risk is high
        rule4 = min(bp_systolic_fuzzy['high'], bmi_fuzzy['overweight'])
        
        # Rule 5: IF bp_systolic is normal AND bp_diastolic is normal AND bmi is normal THEN risk is low
        rule5 = min(bp_systolic_fuzzy['normal'], 
                   bp_diastolic_fuzzy['normal'], 
                   bmi_fuzzy['normal'])
        
        # Combine rules
        risk_levels = {
            'very_high': max(rule1, rule2, rule3),
            'high': rule4,
            'low': rule5
        }
        
        return risk_levels
    
    @staticmethod
    def defuzzify(risk_levels):
        """
        Defuzzify to get a crisp risk percentage
        Using centroid method
        """
        # Define centers for each risk level
        centers = {
            'low': 15,
            'medium': 50,
            'high': 75,
            'very_high': 90
        }
        
        total_weight = 0
        weighted_sum = 0
        
        for level, membership in risk_levels.items():
            if level in centers and membership > 0:
                weighted_sum += centers[level] * membership
                total_weight += membership
        
        if total_weight > 0:
            return weighted_sum / total_weight
        return 0
    
    def diagnose_diabetes(self, blood_sugar, bmi):
        """Diagnose diabetes risk"""
        # Fuzzify inputs
        blood_sugar_fuzzy = self.fuzzify_blood_sugar(blood_sugar)
        bmi_fuzzy = self.fuzzify_bmi(bmi)
        
        # Apply rules
        risk_levels = self.apply_diabetes_rules(blood_sugar_fuzzy, bmi_fuzzy)
        
        # Defuzzify
        risk_percentage = self.defuzzify(risk_levels)
        
        # Determine risk category
        if risk_percentage >= 80:
            risk_category = "Very High"
        elif risk_percentage >= 60:
            risk_category = "High"
        elif risk_percentage >= 40:
            risk_category = "Medium"
        else:
            risk_category = "Low"
        
        return {
            'disease': 'Diabetes',
            'risk_percentage': round(risk_percentage, 2),
            'risk_category': risk_category,
            'blood_sugar': blood_sugar,
            'bmi': bmi,
            'fuzzy_values': {
                'blood_sugar': blood_sugar_fuzzy,
                'bmi': bmi_fuzzy,
                'risk_levels': risk_levels
            }
        }
    
    def diagnose_hypertension(self, bp_systolic, bp_diastolic, bmi):
        """Diagnose hypertension risk"""
        # Fuzzify inputs
        bp_systolic_fuzzy = self.fuzzify_bp_systolic(bp_systolic)
        bp_diastolic_fuzzy = self.fuzzify_bp_diastolic(bp_diastolic)
        bmi_fuzzy = self.fuzzify_bmi(bmi)
        
        # Apply rules
        risk_levels = self.apply_hypertension_rules(bp_systolic_fuzzy, bp_diastolic_fuzzy, bmi_fuzzy)
        
        # Defuzzify
        risk_percentage = self.defuzzify(risk_levels)
        
        # Determine risk category
        if risk_percentage >= 80:
            risk_category = "Very High"
        elif risk_percentage >= 60:
            risk_category = "High"
        elif risk_percentage >= 40:
            risk_category = "Medium"
        else:
            risk_category = "Low"
        
        return {
            'disease': 'Hypertension',
            'risk_percentage': round(risk_percentage, 2),
            'risk_category': risk_category,
            'bp_systolic': bp_systolic,
            'bp_diastolic': bp_diastolic,
            'bmi': bmi,
            'fuzzy_values': {
                'bp_systolic': bp_systolic_fuzzy,
                'bp_diastolic': bp_diastolic_fuzzy,
                'bmi': bmi_fuzzy,
                'risk_levels': risk_levels
            }
        }


class MedicalExpertSystem:
    """Medical expert system with recommendations"""
    
    @staticmethod
    def get_diabetes_recommendations(result):
        """Get recommendations for diabetes diagnosis"""
        risk = result['risk_percentage']
        recommendations = []
        
        if risk >= 80:
            recommendations = [
                "⚠️ URGENT: Immediate medical consultation required",
                "📊 Monitor blood sugar 3-4 times daily",
                "🍽️ Strict carbohydrate-controlled diet",
                "💊 Medication likely necessary - consult doctor",
                "🏥 Consider hospitalization if symptoms worsen"
            ]
        elif risk >= 60:
            recommendations = [
                "⚠️ HIGH RISK: Consult doctor within 48 hours",
                "📊 Monitor blood sugar twice daily",
                "🍽️ Reduce sugar and carbohydrate intake",
                "🏃‍♂️ Start regular exercise (30 min/day)",
                "⚖️ Aim for 5-10% weight loss"
            ]
        elif risk >= 40:
            recommendations = [
                "⚠️ MODERATE RISK: Schedule doctor appointment",
                "📊 Check blood sugar weekly",
                "🍽️ Adopt balanced diet with portion control",
                "🚶‍♂️ Regular physical activity",
                "📈 Monitor weight and BMI monthly"
            ]
        else:
            recommendations = [
                "✅ LOW RISK: Maintain healthy lifestyle",
                "📊 Annual blood sugar check recommended",
                "🍎 Balanced diet with whole grains",
                "🚴‍♂️ Regular exercise 150 min/week",
                "😊 Stress management and good sleep"
            ]
        
        # Add specific advice based on values
        if result['blood_sugar'] > 200:
            recommendations.append("🚨 CRITICAL: Blood sugar >200 - Seek emergency care")
        elif result['blood_sugar'] > 126:
            recommendations.append("⚠️ Warning: Fasting blood sugar above normal range")
        
        if result['bmi'] > 30:
            recommendations.append("⚖️ Important: Weight reduction needed")
        
        return recommendations
    
    @staticmethod
    def get_hypertension_recommendations(result):
        """Get recommendations for hypertension diagnosis"""
        risk = result['risk_percentage']
        recommendations = []
        
        if risk >= 80:
            recommendations = [
                "🚨 EMERGENCY: Seek immediate medical attention",
                "💓 Monitor BP every 2-4 hours",
                "🧂 Restrict salt intake completely (<2g/day)",
                "💊 Emergency medication may be needed",
                "🛌 Rest and avoid any strenuous activity"
            ]
        elif risk >= 60:
            recommendations = [
                "⚠️ HIGH RISK: Consult doctor within 24 hours",
                "💓 Monitor BP twice daily",
                "🧂 Severe salt restriction (<3g/day)",
                "💊 Start/continue prescribed medication",
                "😌 Practice relaxation techniques"
            ]
        elif risk >= 40:
            recommendations = [
                "⚠️ MODERATE RISK: See doctor this week",
                "💓 Check BP every other day",
                "🧂 Moderate salt restriction (<5g/day)",
                "🏃‍♂️ Regular aerobic exercise",
                "🍎 DASH diet recommended"
            ]
        else:
            recommendations = [
                "✅ LOW RISK: Maintain preventive measures",
                "💓 Monthly BP monitoring",
                "🧂 Limit salt to <6g/day",
                "🚶‍♂️ Regular physical activity",
                "⚖️ Maintain healthy weight"
            ]
        
        # Add specific advice based on values
        if result['bp_systolic'] > 180 or result['bp_diastolic'] > 120:
            recommendations.append("🚨 HYPERTENSIVE CRISIS: Go to emergency room NOW")
        elif result['bp_systolic'] > 140 or result['bp_diastolic'] > 90:
            recommendations.append("⚠️ Clinical hypertension confirmed - treatment needed")
        
        if result['bmi'] > 25:
            recommendations.append("⚖️ Weight loss will help lower blood pressure")
        
        return recommendations
    
    @staticmethod
    def print_detailed_report(result, recommendations):
        """Print detailed diagnosis report"""
        print(f"\n{'='*60}")
        print(f"DIAGNOSIS: {result['disease']}")
        print(f"{'='*60}")
        
        print(f"\n📊 RISK ASSESSMENT:")
        print(f"  Risk Level: {result['risk_category']}")
        print(f"  Risk Score: {result['risk_percentage']}%")
        
        print(f"\n📋 PATIENT DATA:")
        if result['disease'] == 'Diabetes':
            print(f"  Blood Sugar: {result['blood_sugar']} mg/dL")
            print(f"  BMI: {result['bmi']} kg/m²")
        else:  # Hypertension
            print(f"  Blood Pressure: {result['bp_systolic']}/{result['bp_diastolic']} mmHg")
            print(f"  BMI: {result['bmi']} kg/m²")
        
        print(f"\n🧠 FUZZY LOGIC ANALYSIS:")
        print("  Membership Values:")
        for key, value in result['fuzzy_values'].items():
            if key != 'risk_levels':
                print(f"    {key}:")
                for subkey, subvalue in value.items():
                    if subvalue > 0:
                        print(f"      {subkey}: {subvalue:.2f}")
        
        print(f"\n⚖️ APPLIED RULES:")
        for level, value in result['fuzzy_values']['risk_levels'].items():
            if value > 0:
                print(f"  Rule activated: {level} risk (strength: {value:.2f})")
        
        print(f"\n💡 RECOMMENDATIONS:")
        for i, rec in enumerate(recommendations, 1):
            print(f"  {i}. {rec}")
        
        print(f"\n{'='*60}")
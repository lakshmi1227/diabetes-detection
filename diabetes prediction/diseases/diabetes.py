"""
Diabetes-specific fuzzy logic functions
"""

class DiabetesFuzzySystem:
    """Diabetes-specific fuzzy logic system"""
    
    @staticmethod
    def interpret_result(result):
        """Interpret diabetes diagnosis result"""
        risk = result['risk_percentage']
        
        interpretation = {
            'diagnosis': result['disease'],
            'risk_score': risk,
            'risk_level': result['risk_level'],
            'recommendations': []
        }
        
        # Add recommendations based on risk level
        if risk >= 80:
            interpretation['recommendations'] = [
                "Immediate medical consultation required",
                "Regular blood sugar monitoring",
                "Strict diet control",
                "Medication may be necessary"
            ]
        elif risk >= 60:
            interpretation['recommendations'] = [
                "Consult doctor within a week",
                "Monitor blood sugar twice daily",
                "Start lifestyle modifications",
                "Consider medication"
            ]
        elif risk >= 40:
            interpretation['recommendations'] = [
                "Consult doctor for evaluation",
                "Monitor blood sugar weekly",
                "Improve diet and exercise",
                "Weight management recommended"
            ]
        else:
            interpretation['recommendations'] = [
                "Maintain healthy lifestyle",
                "Annual checkup recommended",
                "Balanced diet and regular exercise"
            ]
        
        # Add specific advice based on blood sugar levels
        if result['blood_sugar'] > 200:
            interpretation['recommendations'].append("Critical: Blood sugar dangerously high")
        elif result['blood_sugar'] > 126:
            interpretation['recommendations'].append("Warning: Blood sugar above normal range")
        
        return interpretation
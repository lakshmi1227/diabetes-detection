"""
Hypertension-specific fuzzy logic functions
"""

class HypertensionFuzzySystem:
    """Hypertension-specific fuzzy logic system"""
    
    @staticmethod
    def interpret_result(result):
        """Interpret hypertension diagnosis result"""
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
                "Emergency: Seek immediate medical attention",
                "Monitor BP every 4 hours",
                "Restrict salt intake completely",
                "Avoid strenuous activities"
            ]
        elif risk >= 60:
            interpretation['recommendations'] = [
                "Consult doctor within 48 hours",
                "Monitor BP twice daily",
                "Reduce salt intake",
                "Start antihypertensive medication if prescribed"
            ]
        elif risk >= 40:
            interpretation['recommendations'] = [
                "Schedule doctor appointment",
                "Monitor BP weekly",
                "Moderate salt restriction",
                "Regular exercise recommended"
            ]
        else:
            interpretation['recommendations'] = [
                "Maintain healthy lifestyle",
                "Regular BP monitoring",
                "Balanced diet with low salt",
                "Stress management"
            ]
        
        # Add specific advice based on BP levels
        if result['bp_systolic'] > 180 or result['bp_diastolic'] > 120:
            interpretation['recommendations'].append("CRISIS: Hypertensive emergency - Go to ER")
        elif result['bp_systolic'] > 140 or result['bp_diastolic'] > 90:
            interpretation['recommendations'].append("High BP confirmed - Medical intervention needed")
        
        return interpretation
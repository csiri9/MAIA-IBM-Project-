"""
MAIA Recommendation Engine

Generates conservation recommendations
based on ecosystem conditions.
"""


def generate_recommendations(
    risk_level,
    health_score,
    temperature,
    plastic_density,
    dissolved_oxygen,
    coral_health,
    biodiversity
):

    recommendations = []
    threats = []

    
    # Temperature Analysis


    if temperature > 30:
        threats.append("Elevated ocean temperature may cause coral bleaching.")
        recommendations.append(
            "Increase reef temperature monitoring and climate resilience programs."
        )


    # Plastic Pollution
   

    if plastic_density > 70:
        threats.append("High marine plastic concentration detected.")
        recommendations.append(
            "Launch coastal cleanup drives and strengthen plastic waste management."
        )

    
    # Dissolved Oxygen
  

    if dissolved_oxygen < 5:
        threats.append("Low dissolved oxygen threatens marine biodiversity.")
        recommendations.append(
            "Investigate pollution sources and improve water quality monitoring."
        )

    
    # Coral Health
   

    if coral_health < 50:
        threats.append("Coral ecosystem is under severe stress.")
        recommendations.append(
            "Initiate coral restoration and restrict destructive fishing activities."
        )

    
    # Biodiversity
    

    if biodiversity < 50:
        threats.append("Marine biodiversity is declining.")
        recommendations.append(
            "Expand protected marine zones and biodiversity conservation efforts."
        )

    
    # Risk-Based Actions
    

    if risk_level == "High":
        priority = "Critical"
        recommendations.append(
            "Deploy emergency marine conservation response teams immediately."
        )

    elif risk_level == "Medium":
        priority = "High"
        recommendations.append(
            "Increase ecosystem monitoring and schedule conservation interventions."
        )

    else:
        priority = "Normal"
        recommendations.append(
            "Continue routine monitoring and preventive conservation practices."
        )

    
    # Health Status
    

    if health_score >= 80:
        status = "Healthy"

    elif health_score >= 60:
        status = "Stable"

    elif health_score >= 40:
        status = "Vulnerable"

    else:
        status = "Critical"

    return {
        "priority": priority,
        "status": status,
        "threats": threats,
        "recommendations": recommendations
    }
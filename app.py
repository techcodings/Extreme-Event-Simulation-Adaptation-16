# extreme event planner app
import os
from datetime import datetime, timedelta
from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import numpy as np
import json
import plotly
import plotly.graph_objs as go
import plotly.express as px
import io

app = Flask(__name__)

# Sample data
SAMPLE_FARMS = [
    {'id': 1, 'name': 'River Valley Farm', 'crop': 'Wheat', 'area_ha': 50, 'soil': 'Loam'},
    {'id': 2, 'name': 'Hilltop Farm', 'crop': 'Corn', 'area_ha': 75, 'soil': 'Clay'},
    {'id': 3, 'name': 'Plains Farm', 'crop': 'Soybean', 'area_ha': 30, 'soil': 'Sandy'}
]

@app.route('/')
def index():
    return render_template('index.html', farms=SAMPLE_FARMS)

@app.route('/simulation')
def simulation():
    return render_template('simulation.html', farms=SAMPLE_FARMS)

@app.route('/risk-map')
def risk_map():
    return render_template('risk-map.html')

@app.route('/recommendations')
def recommendations():
    return render_template('recommendations.html')

@app.route('/api/get_risk_assessment', methods=['POST'])
def get_risk_assessment():
    """Get risk assessment for a farm"""
    try:
        data = request.json
        farm_id = data.get('farm_id')
        
        # Generate risk assessment
        risks = {
            'flood_risk': np.random.uniform(0.1, 0.9),
            'drought_risk': np.random.uniform(0.1, 0.9),
            'heatwave_risk': np.random.uniform(0.1, 0.9),
            'storm_risk': np.random.uniform(0.1, 0.9),
            'overall_risk': np.random.uniform(0.3, 0.8)
        }
        
        # Historical events
        events = [
            {'year': 2020, 'type': 'Drought', 'severity': 'Moderate', 'loss': '15%'},
            {'year': 2021, 'type': 'Flood', 'severity': 'High', 'loss': '25%'},
            {'year': 2022, 'type': 'Heatwave', 'severity': 'Low', 'loss': '8%'},
            {'year': 2023, 'type': 'Storm', 'severity': 'Moderate', 'loss': '12%'}
        ]
        
        return jsonify({
            'success': True,
            'risks': risks,
            'historical_events': events,
            'risk_level': get_risk_level(risks['overall_risk'])
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/run_simulation', methods=['POST'])
def run_simulation():
    """Run extreme event simulation"""
    try:
        data = request.json
        event_type = data.get('event_type', 'flood')
        severity = data.get('severity', 'moderate')
        
        # Generate simulation results
        simulation = {
            'event_type': event_type,
            'severity': severity,
            'predicted_loss': simulate_loss(event_type, severity),
            'affected_area': np.random.uniform(0.1, 0.8),
            'duration_days': np.random.randint(3, 21),
            'recovery_time': np.random.randint(30, 180),
            'financial_impact': np.random.uniform(5000, 50000)
        }
        
        # Recommendations
        recommendations = get_event_recommendations(event_type, severity)
        
        # Timeline
        timeline = generate_timeline(event_type, severity)
        
        return jsonify({
            'success': True,
            'simulation': simulation,
            'recommendations': recommendations,
            'timeline': timeline
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get_resilience_score', methods=['POST'])
def get_resilience_score():
    """Calculate resilience score"""
    try:
        data = request.json
        
        # Calculate resilience score
        score = np.random.uniform(40, 95)
        
        # Factors affecting resilience
        factors = {
            'soil_health': np.random.uniform(0.5, 1.0),
            'water_management': np.random.uniform(0.5, 1.0),
            'crop_diversity': np.random.uniform(0.3, 1.0),
            'infrastructure': np.random.uniform(0.4, 1.0),
            'emergency_preparedness': np.random.uniform(0.3, 1.0)
        }
        
        # Improvement suggestions
        improvements = [
            'Improve irrigation systems',
            'Implement soil conservation practices',
            'Diversify crop varieties',
            'Install weather monitoring stations',
            'Create emergency response plan'
        ]
        
        return jsonify({
            'success': True,
            'resilience_score': score,
            'factors': factors,
            'improvements': improvements,
            'score_category': get_score_category(score)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/generate_risk_map', methods=['POST'])
def generate_risk_map():
    """Generate risk map data"""
    try:
        # Generate sample risk map data
        grid_size = 10
        risk_data = []
        
        for x in range(grid_size):
            for y in range(grid_size):
                risk_level = np.random.uniform(0.1, 0.9)
                risk_data.append({
                    'x': x,
                    'y': y,
                    'risk': risk_level,
                    'type': np.random.choice(['Flood', 'Drought', 'Heatwave', 'Storm']),
                    'severity': np.random.choice(['Low', 'Medium', 'High'])
                })
        
        # Hotspots
        hotspots = [
            {'x': 2, 'y': 3, 'radius': 2, 'risk': 0.8, 'type': 'Flood'},
            {'x': 7, 'y': 5, 'radius': 1.5, 'risk': 0.9, 'type': 'Drought'},
            {'x': 4, 'y': 8, 'radius': 2.5, 'risk': 0.7, 'type': 'Heatwave'}
        ]
        
        return jsonify({
            'success': True,
            'risk_data': risk_data,
            'hotspots': hotspots,
            'grid_size': grid_size
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get_adaptation_strategies', methods=['POST'])
def get_adaptation_strategies():
    """Get adaptation strategies"""
    try:
        data = request.json
        event_types = data.get('event_types', [])
        
        strategies = {
            'flood': [
                'Install drainage systems',
                'Build raised beds',
                'Plant flood-tolerant crops',
                'Create water retention ponds',
                'Implement contour farming'
            ],
            'drought': [
                'Install drip irrigation',
                'Use drought-resistant crops',
                'Implement rainwater harvesting',
                'Apply mulch for moisture retention',
                'Practice conservation tillage'
            ],
            'heatwave': [
                'Install shade structures',
                'Use heat-tolerant varieties',
                'Adjust planting schedules',
                'Implement evaporative cooling',
                'Increase irrigation frequency'
            ],
            'storm': [
                'Install windbreaks',
                'Secure infrastructure',
                'Implement crop insurance',
                'Create emergency shelters',
                'Develop evacuation plans'
            ]
        }
        
        # Filter strategies based on selected event types
        filtered_strategies = []
        for event in event_types:
            filtered_strategies.extend(strategies.get(event, []))
        
        # Remove duplicates
        filtered_strategies = list(set(filtered_strategies))
        
        return jsonify({
            'success': True,
            'strategies': filtered_strategies,
            'total_strategies': len(filtered_strategies)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/create_emergency_plan', methods=['POST'])
def create_emergency_plan():
    """Create emergency action plan"""
    try:
        data = request.json
        farm_id = data.get('farm_id')
        event_type = data.get('event_type')
        
        # Generate emergency plan
        plan = {
            'plan_id': f"EP-{farm_id}-{datetime.now().strftime('%Y%m%d')}",
            'created': datetime.now().isoformat(),
            'event_type': event_type,
            'farm_id': farm_id,
            'actions': {
                'pre_event': [
                    'Monitor weather forecasts daily',
                    'Secure loose equipment and materials',
                    'Check drainage systems',
                    'Review insurance coverage',
                    'Notify emergency contacts'
                ],
                'during_event': [
                    'Ensure all personnel are safe',
                    'Monitor water levels',
                    'Document damage with photos',
                    'Follow evacuation procedures if needed',
                    'Stay informed through official channels'
                ],
                'post_event': [
                    'Assess damage and document losses',
                    'Contact insurance provider',
                    'Begin cleanup and repairs',
                    'Evaluate response effectiveness',
                    'Update emergency plan based on lessons learned'
                ]
            },
            'contacts': [
                {'name': 'Local Emergency Services', 'phone': '911'},
                {'name': 'Farm Manager', 'phone': '555-0123'},
                {'name': 'Insurance Provider', 'phone': '555-0456'},
                {'name': 'Agricultural Extension', 'phone': '555-0789'}
            ]
        }
        
        # Generate PDF download link (simulated)
        download_url = f'/api/download/emergency_plan_{plan["plan_id"]}.pdf'
        
        return jsonify({
            'success': True,
            'plan': plan,
            'download_url': download_url
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

# Helper functions
def get_risk_level(risk_score):
    if risk_score < 0.3:
        return 'Low'
    elif risk_score < 0.6:
        return 'Medium'
    else:
        return 'High'

def simulate_loss(event_type, severity):
    base_loss = {
        'flood': 0.25,
        'drought': 0.35,
        'heatwave': 0.20,
        'storm': 0.30
    }
    
    severity_multiplier = {
        'low': 0.5,
        'moderate': 1.0,
        'high': 1.5
    }
    
    return round(base_loss.get(event_type, 0.25) * severity_multiplier.get(severity.lower(), 1.0) * 100, 1)

def get_event_recommendations(event_type, severity):
    recommendations = {
        'flood': [
            'Install drainage pumps',
            'Move equipment to higher ground',
            'Stock sandbags',
            'Clear drainage channels'
        ],
        'drought': [
            'Implement water rationing',
            'Use drought-resistant crops',
            'Install soil moisture sensors',
            'Apply water-retaining mulch'
        ],
        'heatwave': [
            'Increase irrigation frequency',
            'Provide shade for livestock',
            'Adjust work hours',
            'Monitor crop stress'
        ],
        'storm': [
            'Secure loose items',
            'Trim trees near structures',
            'Check drainage systems',
            'Prepare emergency kit'
        ]
    }
    
    return recommendations.get(event_type, [])

def generate_timeline(event_type, severity):
    if event_type == 'flood':
        return [
            {'day': 0, 'event': 'Heavy rainfall begins'},
            {'day': 1, 'event': 'River levels start rising'},
            {'day': 2, 'event': 'Flood warning issued'},
            {'day': 3, 'event': 'Fields begin flooding'},
            {'day': 5, 'event': 'Peak flood level'},
            {'day': 7, 'event': 'Water begins receding'},
            {'day': 14, 'event': 'Field assessment possible'}
        ]
    elif event_type == 'drought':
        return [
            {'day': 0, 'event': 'Rainfall deficit begins'},
            {'day': 7, 'event': 'Soil moisture decreases'},
            {'day': 14, 'event': 'Crop stress visible'},
            {'day': 21, 'event': 'Water restrictions implemented'},
            {'day': 30, 'event': 'Yield reduction expected'}
        ]
    else:
        return [
            {'day': 0, 'event': 'Event begins'},
            {'day': 2, 'event': 'Peak intensity'},
            {'day': 5, 'event': 'Recovery begins'},
            {'day': 10, 'event': 'Damage assessment'}
        ]

def get_score_category(score):
    if score >= 80:
        return 'Excellent'
    elif score >= 60:
        return 'Good'
    elif score >= 40:
        return 'Fair'
    else:
        return 'Needs Improvement'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=True)
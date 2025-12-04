// Extreme Event Planner Main JavaScript

async function loadFarmData() {
    const farmId = document.getElementById('farmSelect').value;
    if (!farmId) {
        alert('Please select a farm first');
        return;
    }
    
    // Load risk assessment
    loadRiskAssessment(farmId);
    
    // Load resilience score
    loadResilienceScore(farmId);
}

async function loadRiskAssessment(farmId) {
    const container = document.getElementById('riskAssessmentContainer');
    container.innerHTML = '<div class="text-center py-4"><div class="spinner-border text-primary"></div><p class="mt-2">Loading risk assessment...</p></div>';
    
    try {
        const response = await fetch('/api/get_risk_assessment', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({farm_id: farmId})
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayRiskAssessment(data);
        }
    } catch (error) {
        container.innerHTML = `<div class="alert alert-danger">Error: ${error.message}</div>`;
    }
}

function displayRiskAssessment(data) {
    const container = document.getElementById('riskAssessmentContainer');
    const risks = data.risks;
    
    container.innerHTML = `
        <div class="row">
            <div class="col-md-6">
                <h5>Risk Levels</h5>
                <div class="mb-3">
                    <div class="d-flex justify-content-between mb-1">
                        <span>Flood Risk</span>
                        <span>${(risks.flood_risk * 100).toFixed(0)}%</span>
                    </div>
                    <div class="progress" style="height: 20px;">
                        <div class="progress-bar bg-primary" style="width: ${risks.flood_risk * 100}%"></div>
                    </div>
                </div>
                
                <div class="mb-3">
                    <div class="d-flex justify-content-between mb-1">
                        <span>Drought Risk</span>
                        <span>${(risks.drought_risk * 100).toFixed(0)}%</span>
                    </div>
                    <div class="progress" style="height: 20px;">
                        <div class="progress-bar bg-warning" style="width: ${risks.drought_risk * 100}%"></div>
                    </div>
                </div>
                
                <div class="mb-3">
                    <div class="d-flex justify-content-between mb-1">
                        <span>Heatwave Risk</span>
                        <span>${(risks.heatwave_risk * 100).toFixed(0)}%</span>
                    </div>
                    <div class="progress" style="height: 20px;">
                        <div class="progress-bar bg-danger" style="width: ${risks.heatwave_risk * 100}%"></div>
                    </div>
                </div>
                
                <div class="mb-3">
                    <div class="d-flex justify-content-between mb-1">
                        <span>Storm Risk</span>
                        <span>${(risks.storm_risk * 100).toFixed(0)}%</span>
                    </div>
                    <div class="progress" style="height: 20px;">
                        <div class="progress-bar bg-info" style="width: ${risks.storm_risk * 100}%"></div>
                    </div>
                </div>
                
                <div class="alert alert-${data.risk_level === 'High' ? 'danger' : data.risk_level === 'Medium' ? 'warning' : 'success'}">
                    <strong>Overall Risk Level:</strong> ${data.risk_level} (${(risks.overall_risk * 100).toFixed(0)}%)
                </div>
            </div>
            
            <div class="col-md-6">
                <h5>Historical Events</h5>
                <div class="list-group">
                    ${data.historical_events.map(event => `
                        <div class="list-group-item event-${event.type.toLowerCase()}">
                            <div class="d-flex justify-content-between">
                                <strong>${event.type} (${event.year})</strong>
                                <span class="badge bg-${event.severity === 'High' ? 'danger' : event.severity === 'Moderate' ? 'warning' : 'secondary'}">
                                    ${event.severity}
                                </span>
                            </div>
                            <div class="text-muted small">Yield Loss: ${event.loss}</div>
                        </div>
                    `).join('')}
                </div>
                
                <div class="mt-3">
                    <button class="btn btn-outline-primary btn-sm" onclick="viewHistoricalDetails()">
                        <i class="bi bi-clock-history me-1"></i>View Detailed History
                    </button>
                </div>
            </div>
        </div>
    `;
}

async function loadResilienceScore(farmId) {
    const container = document.getElementById('resilienceContainer');
    
    try {
        const response = await fetch('/api/get_resilience_score', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({farm_id: farmId})
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayResilienceScore(data);
        }
    } catch (error) {
        console.error('Error loading resilience score:', error);
    }
}

function displayResilienceScore(data) {
    const container = document.getElementById('resilienceContainer');
    const category = data.score_category.toLowerCase();
    
    container.innerHTML = `
        <div class="row">
            <div class="col-md-4">
                <div class="resilience-gauge gauge-${category}">
                    ${data.resilience_score.toFixed(0)}
                </div>
                <div class="text-center mt-2">
                    <strong>${data.score_category}</strong>
                    <div class="text-muted">Resilience Score</div>
                </div>
            </div>
            
            <div class="col-md-8">
                <h5>Resilience Factors</h5>
                <div class="row">
                    ${Object.entries(data.factors).map(([factor, value]) => `
                        <div class="col-6 mb-3">
                            <div class="d-flex justify-content-between">
                                <span>${factor.replace('_', ' ')}</span>
                                <span>${(value * 100).toFixed(0)}%</span>
                            </div>
                            <div class="progress" style="height: 10px;">
                                <div class="progress-bar bg-success" style="width: ${value * 100}%"></div>
                            </div>
                        </div>
                    `).join('')}
                </div>
                
                <div class="mt-3">
                    <h6>Improvement Suggestions</h6>
                    <ul class="list-group">
                        ${data.improvements.map(imp => `
                            <li class="list-group-item">
                                <i class="bi bi-check-circle text-success me-2"></i>
                                ${imp}
                            </li>
                        `).join('')}
                    </ul>
                </div>
            </div>
        </div>
    `;
}

async function runQuickSimulation(eventType) {
    const container = document.getElementById('simulationResultsContainer');
    
    // Show loading
    container.innerHTML = `
        <div class="card">
            <div class="card-body text-center py-5">
                <div class="spinner-border text-warning"></div>
                <h5 class="mt-3">Running ${eventType} simulation...</h5>
            </div>
        </div>
    `;
    
    try {
        const response = await fetch('/api/run_simulation', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({event_type: eventType, severity: 'moderate'})
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayQuickSimulationResults(data);
        }
    } catch (error) {
        container.innerHTML = `<div class="alert alert-danger">Error: ${error.message}</div>`;
    }
}

function displayQuickSimulationResults(data) {
    const container = document.getElementById('simulationResultsContainer');
    const sim = data.simulation;
    
    container.innerHTML = `
        <div class="card simulation-result">
            <div class="card-header bg-${sim.event_type === 'flood' ? 'primary' : sim.event_type === 'drought' ? 'warning' : sim.event_type === 'heatwave' ? 'danger' : 'info'} text-white">
                <h5 class="mb-0">${sim.event_type.toUpperCase()} Simulation Results</h5>
            </div>
            <div class="card-body">
                <div class="row">
                    <div class="col-md-3">
                        <div class="text-center p-3">
                            <div class="display-6 text-danger">${sim.predicted_loss}%</div>
                            <small class="text-muted">Predicted Yield Loss</small>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="text-center p-3">
                            <div class="display-6 text-warning">${(sim.affected_area * 100).toFixed(0)}%</div>
                            <small class="text-muted">Affected Area</small>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="text-center p-3">
                            <div class="display-6 text-info">${sim.duration_days} days</div>
                            <small class="text-muted">Duration</small>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="text-center p-3">
                            <div class="display-6 text-success">$${sim.financial_impact.toLocaleString()}</div>
                            <small class="text-muted">Financial Impact</small>
                        </div>
                    </div>
                </div>
                
                <div class="mt-4">
                    <h6>Recommended Actions</h6>
                    <div class="row">
                        ${data.recommendations.map((rec, index) => `
                            <div class="col-md-6 mb-2">
                                <div class="alert alert-light">
                                    <i class="bi bi-check-circle text-success me-2"></i>
                                    ${rec}
                                </div>
                            </div>
                        `).join('')}
                    </div>
                </div>
                
                <div class="mt-3">
                    <button class="btn btn-primary" onclick="saveQuickSimulation('${sim.event_type}')">
                        <i class="bi bi-save me-2"></i>Save Results
                    </button>
                    <button class="btn btn-outline-secondary ms-2" onclick="closeSimulationResults()">
                        Close
                    </button>
                </div>
            </div>
        </div>
    `;
}

function saveQuickSimulation(eventType) {
    alert(`${eventType.toUpperCase()} simulation results saved to your simulation history.`);
}

function closeSimulationResults() {
    document.getElementById('simulationResultsContainer').innerHTML = '';
}

async function createEmergencyPlan() {
    const eventType = document.getElementById('planEventType').value;
    const farmId = document.getElementById('planFarmId').value;
    
    if (!eventType || !farmId) {
        alert('Please select both event type and farm');
        return;
    }
    
    const container = document.getElementById('emergencyPlanContainer');
    container.innerHTML = '<div class="text-center py-4"><div class="spinner-border text-danger"></div><p>Creating emergency plan...</p></div>';
    
    try {
        const response = await fetch('/api/create_emergency_plan', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({event_type: eventType, farm_id: farmId})
        });
        
        const data = await response.json();
        
        if (data.success) {
            displayEmergencyPlan(data.plan);
        }
    } catch (error) {
        container.innerHTML = `<div class="alert alert-danger">Error: ${error.message}</div>`;
    }
}

function displayEmergencyPlan(plan) {
    const container = document.getElementById('emergencyPlanContainer');
    
    container.innerHTML = `
        <div class="card border-success">
            <div class="card-header bg-success text-white">
                <h5 class="mb-0">Emergency Action Plan - ${plan.event_type.toUpperCase()}</h5>
            </div>
            <div class="card-body">
                <div class="mb-3">
                    <strong>Plan ID:</strong> ${plan.plan_id}<br>
                    <strong>Created:</strong> ${new Date(plan.created).toLocaleDateString()}<br>
                    <strong>Farm ID:</strong> ${plan.farm_id}
                </div>
                
                <h6>Pre-Event Actions</h6>
                <ul class="list-group mb-3">
                    ${plan.actions.pre_event.map(action => `
                        <li class="list-group-item">
                            <i class="bi bi-check-circle text-success me-2"></i>
                            ${action}
                        </li>
                    `).join('')}
                </ul>
                
                <h6>During Event Actions</h6>
                <ul class="list-group mb-3">
                    ${plan.actions.during_event.map(action => `
                        <li class="list-group-item">
                            <i class="bi bi-exclamation-triangle text-warning me-2"></i>
                            ${action}
                        </li>
                    `).join('')}
                </ul>
                
                <h6>Post-Event Actions</h6>
                <ul class="list-group mb-3">
                    ${plan.actions.post_event.map(action => `
                        <li class="list-group-item">
                            <i class="bi bi-arrow-clockwise text-info me-2"></i>
                            ${action}
                        </li>
                    `).join('')}
                </ul>
                
                <h6>Emergency Contacts</h6>
                <div class="table-responsive">
                    <table class="table table-sm">
                        ${plan.contacts.map(contact => `
                            <tr>
                                <td>${contact.name}</td>
                                <td>${contact.phone}</td>
                            </tr>
                        `).join('')}
                    </table>
                </div>
                
                <div class="mt-3">
                    <button class="btn btn-success" onclick="downloadEmergencyPlan('${plan.plan_id}')">
                        <i class="bi bi-download me-2"></i>Download PDF
                    </button>
                    <button class="btn btn-outline-primary ms-2" onclick="printEmergencyPlan()">
                        <i class="bi bi-printer me-2"></i>Print Plan
                    </button>
                </div>
            </div>
        </div>
    `;
}

function downloadEmergencyPlan(planId) {
    alert(`Downloading emergency plan: ${planId}.pdf\n\nIn production, this would download the PDF file.`);
}

function printEmergencyPlan() {
    window.print();
}

function viewHistoricalDetails() {
    alert('Historical event details would open in a detailed view or modal.');
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // Check for farm in URL
    const urlParams = new URLSearchParams(window.location.search);
    const farmId = urlParams.get('farm');
    
    if (farmId) {
        document.getElementById('farmSelect').value = farmId;
        loadFarmData();
    }
});
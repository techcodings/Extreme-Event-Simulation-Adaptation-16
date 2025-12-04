import numpy as np
import pandas as pd
from datetime import datetime, timedelta

class DataGenerator:
    """Generate sample data for extreme event simulations"""
    
    @staticmethod
    def generate_climate_data(years=5):
        """Generate historical climate data"""
        dates = pd.date_range(end=datetime.now(), periods=years*365, freq='D')
        
        data = {
            'date': dates,
            'temperature': DataGenerator._generate_temperature(dates),
            'precipitation': DataGenerator._generate_precipitation(dates),
            'humidity': DataGenerator._generate_humidity(dates),
            'wind_speed': DataGenerator._generate_wind_speed(dates)
        }
        
        return pd.DataFrame(data)
    
    @staticmethod
    def _generate_temperature(dates):
        """Generate temperature data with seasonal patterns"""
        base = 15
        seasonal = 15 * np.sin(2 * np.pi * dates.dayofyear / 365)
        noise = np.random.normal(0, 5, len(dates))
        
        return base + seasonal + noise
    
    @staticmethod
    def _generate_precipitation(dates):
        """Generate precipitation data"""
        # Seasonal pattern
        seasonal = 10 * (1 + np.sin(2 * np.pi * dates.dayofyear / 365 - np.pi/2))
        
        # Random events
        events = np.random.exponential(5, len(dates))
        
        # Combine and clip
        precip = seasonal + events
        precip[precip < 0] = 0
        
        return precip
    
    @staticmethod
    def _generate_humidity(dates):
        """Generate humidity data"""
        base = 60
        seasonal = 20 * np.sin(2 * np.pi * dates.dayofyear / 365)
        noise = np.random.normal(0, 10, len(dates))
        
        humidity = base + seasonal + noise
        return np.clip(humidity, 20, 100)
    
    @staticmethod
    def _generate_wind_speed(dates):
        """Generate wind speed data"""
        base = 5
        seasonal = 5 * np.sin(2 * np.pi * dates.dayofyear / 365)
        events = np.random.exponential(3, len(dates))
        
        wind = base + seasonal + events
        return np.clip(wind, 0, 30)
    
    @staticmethod
    def generate_risk_map(grid_size=10):
        """Generate risk map data"""
        risk_data = []
        
        for x in range(grid_size):
            for y in range(grid_size):
                risk = np.random.uniform(0.1, 0.9)
                event_type = np.random.choice(['Flood', 'Drought', 'Heatwave', 'Storm'])
                
                risk_data.append({
                    'x': x,
                    'y': y,
                    'risk': risk,
                    'type': event_type,
                    'severity': 'High' if risk > 0.7 else 'Medium' if risk > 0.4 else 'Low'
                })
        
        return risk_data
    
    @staticmethod
    def generate_crop_yield_loss(event_type, severity):
        """Generate crop yield loss predictions"""
        base_loss = {
            'flood': {'low': 10, 'moderate': 25, 'high': 40},
            'drought': {'low': 15, 'moderate': 35, 'high': 55},
            'heatwave': {'low': 5, 'moderate': 20, 'high': 35},
            'storm': {'low': 8, 'moderate': 22, 'high': 38}
        }
        
        return base_loss.get(event_type, {}).get(severity, 20)
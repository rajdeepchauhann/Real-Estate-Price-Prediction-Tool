import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from data_scraper import RealEstateDataScraper
from typing import Tuple, Dict, List

class RealEstateModel:
    def __init__(self):
        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        )
        self.scaler = StandardScaler()
        self.data_scraper = RealEstateDataScraper()
        self._initialize_model()

    def _initialize_model(self):
        """Initialize the model with market data"""
        np.random.seed(42)
        n_samples = 1000

        # Generate synthetic training data
        square_feet = np.random.normal(1200, 400, n_samples)
        bedrooms = np.random.randint(1, 6, n_samples)
        bathrooms = np.random.uniform(1, 4, n_samples)
        age = np.random.randint(0, 30, n_samples)
        location_quality = np.random.randint(1, 11, n_samples)

        # Create feature matrix
        X = np.column_stack([
            square_feet,
            bedrooms,
            bathrooms,
            age,
            location_quality
        ])

        # Scale features
        self.scaler.fit(X)
        X_scaled = self.scaler.transform(X)

        # Initialize with base predictions
        base_predictions = np.array([
            self._get_base_prediction({
                'square_feet': sf,
                'bedrooms': bd,
                'bathrooms': ba,
                'age': age,
                'location_quality': lq,
                'city': 'Delhi',
                'area': 'Connaught Place'
            }) for sf, bd, ba, age, lq in X
        ])

        self.model.fit(X_scaled, base_predictions)

    def _get_base_prediction(self, input_data: Dict) -> float:
        """Get base prediction using market data"""
        market_data = self.data_scraper.get_property_data(
            input_data['city'],
            input_data['area']
        )

        if not market_data:
            return 5000000  # Default to 50L if no data available

        base_price = market_data['current_price']
        price_per_sqft = market_data['price_per_sqft']

        # Adjust based on property features
        adjusted_price = (
            base_price +
            (input_data['square_feet'] * price_per_sqft) +
            (input_data['bedrooms'] * 1000000) +  # 10L per bedroom
            (input_data['bathrooms'] * 750000) -  # 7.5L per bathroom
            (input_data['age'] * 50000)  # 50k depreciation per year
        )

        # Location quality adjustment
        location_factor = 1 + (input_data['location_quality'] - 5) * 0.1
        return adjusted_price * location_factor

    def predict_with_future(self, input_data: Dict) -> Tuple[float, List[float], Dict]:
        """Make current and future predictions with market analysis"""
        market_data = self.data_scraper.get_property_data(
            input_data['city'],
            input_data['area']
        )

        X = np.array([
            input_data['square_feet'],
            input_data['bedrooms'],
            input_data['bathrooms'],
            input_data['age'],
            input_data['location_quality']
        ]).reshape(1, -1)

        # Scale input
        X_scaled = self.scaler.transform(X)

        # Get base prediction
        base_prediction = self._get_base_prediction(input_data)

        # Adjust with ML model
        model_prediction = self.model.predict(X_scaled)[0]

        # Combine predictions
        current_prediction = (base_prediction + model_prediction) / 2

        # Calculate future predictions
        future_predictions = []
        investment_years = input_data['investment_years']

        # Base growth rate from market data
        base_growth_rate = market_data['development_score'] / 100

        for year in range(1, investment_years + 1):
            # Compound growth considering multiple factors
            growth_rate = base_growth_rate + (
                (market_data['infrastructure_score'] / 1000) +  # Infrastructure impact
                (market_data['rental_yield'] / 200) +          # Rental yield impact
                (market_data['liquidity_score'] / 1000)        # Liquidity impact
            )

            # Add some market variation
            variation = np.random.uniform(-0.02, 0.02)
            future_price = current_prediction * (1 + growth_rate + variation) ** year
            future_predictions.append(future_price)

        return current_prediction, future_predictions, market_data

    def get_feature_importance(self):
        """Return feature importance as a pandas Series"""
        features = [
            'Square Footage',
            'Bedrooms',
            'Bathrooms',
            'Property Age',
            'Location Rating'
        ]
        importance = self.model.feature_importances_
        return pd.Series(importance, index=features)

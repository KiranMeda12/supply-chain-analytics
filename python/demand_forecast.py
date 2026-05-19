import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")

# Using basic stats models for time series forecasting
try:
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
except ImportError:
    print("Please install statsmodels: pip install statsmodels")
    exit()

def forecast_demand():
    print("Starting Inventory Demand Forecasting...")
    
    # 1. Load Orders Data
    orders = pd.read_csv('../data/processed/orders_clean.csv')
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    
    # 2. Aggregate demand daily for a specific high-volume product category
    # To keep it simple, let's just forecast total daily order quantity across all products
    daily_demand = orders.groupby('order_date')['quantity'].sum().reset_index()
    daily_demand.set_index('order_date', inplace=True)
    
    # Resample to weekly to reduce noise
    weekly_demand = daily_demand.resample('W').sum()
    
    print(f"Historical Data Points (Weeks): {len(weekly_demand)}")
    
    if len(weekly_demand) < 10:
        print("Not enough data to perform robust forecasting.")
        return
        
    # 3. Fit a Holt-Winters Exponential Smoothing Model
    # Note: Trend and seasonal components added if more than 2 years of data, otherwise simplified
    model = ExponentialSmoothing(weekly_demand['quantity'], trend='add', seasonal=None, initialization_method="estimated")
    fit_model = model.fit()
    
    # 4. Forecast for the next 12 weeks
    forecast_steps = 12
    forecast = fit_model.forecast(forecast_steps)
    
    # 5. Format results
    forecast_df = pd.DataFrame({
        'forecast_date': forecast.index,
        'predicted_quantity': np.round(forecast.values, 0)
    })
    
    print("\n--- Demand Forecast for Next 12 Weeks ---")
    print(forecast_df.head())
    
    # Save forecast results
    forecast_df.to_csv('../data/processed/demand_forecast_results.csv', index=False)
    print("\nForecast saved to data/processed/demand_forecast_results.csv")

if __name__ == "__main__":
    forecast_demand()

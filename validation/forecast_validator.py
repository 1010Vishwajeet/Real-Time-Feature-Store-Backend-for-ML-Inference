
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

class ForecastValidator:
    def __init__(self, historical_data_path):
        self.data_path = historical_data_path
        self.df = pd.read_csv(historical_data_path)

    def run_forecast(self, target_column, forecast_periods=7):
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df.set_index('date', inplace=True)
        model = ExponentialSmoothing(self.df[target_column], trend="add", seasonal="add", seasonal_periods=7)
        model_fit = model.fit()
        forecast = model_fit.forecast(forecast_periods)
        return forecast

    def validate_against_actuals(self, actual_df, forecast_column, tolerance=0.1):
        forecast = self.run_forecast(forecast_column, len(actual_df))
        comparison = pd.DataFrame({
            'forecast': forecast,
            'actual': actual_df[forecast_column].values
        })
        comparison['error'] = abs(comparison['forecast'] - comparison['actual']) / comparison['actual']
        comparison['within_tolerance'] = comparison['error'] <= tolerance
        return comparison

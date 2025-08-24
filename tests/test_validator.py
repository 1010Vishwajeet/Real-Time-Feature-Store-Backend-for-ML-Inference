
import unittest
from monitoring.forecast_validator import validate_forecast

class TestForecastValidator(unittest.TestCase):
    def test_validate_forecast_pass(self):
        historical = [100, 110, 120, 130]
        forecast = [125, 135]
        result = validate_forecast(historical, forecast, threshold=20)
        self.assertTrue(result)

    def test_validate_forecast_fail(self):
        historical = [100, 110, 120, 130]
        forecast = [180, 190]
        result = validate_forecast(historical, forecast, threshold=20)
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()

// src/lib.rs
use pyo3::prelude::*;
use pyo3::wrap_pyfunction;

/// Calculate weather risk based on multiple meteorological factors
/// Returns a risk score between 0-10 where higher = more dangerous conditions

#[pyfunction]
pub fn calculate_weather_risk(
    precipitation: f64,  // Could perhaps be optimized by using f32, dont want to create mixed type errors however
    temp_max: f64,       // so for now default f64 works.
    temp_min: f64,       
    wind: f64,           
    weather: &str,       
) -> f64 {               
    
    let mut risk_score = 0.0;  // Initialize risk score, mutable
    
    // Precipitation risk: More rain = higher risk, capped at 50mm
    risk_score += precipitation.min(50.0) / 10.0;
    
    // Temperature extremes risk: Bigger temp swings = higher risk
    let temp_range = temp_max - temp_min;
    risk_score += temp_range.min(20.0) / 5.0;
    
    // Wind risk: Stronger winds = higher risk, capped at 30km/h
    risk_score += wind.min(30.0) / 6.0;
    
    // Weather condition risk: Different weather types have base risk levels, could and should be optimizd later with an actual related .db for accident statistics.
    let weather_risk = match weather {
        "drizzle" => 1.0,  // Light rain - low risk
        "rain"    => 3.0,  // Regular rain - medium risk
        "sun"     => 0.0,  // Sunny - no additional risk
        "snow"    => 4.0,  // Snow - high risk
        "fog"     => 2.0,  // Fog - medium risk
        _         => 1.0,  // Unknown weather - default low risk
    };
    risk_score += weather_risk;
    
    // Ensure final risk score doesn't exceed 10.0
    risk_score.min(10.0)
}

/// Register the module and its functions for Python
#[pymodule]
fn rust_engine(_py: Python, m: &PyModule) -> PyResult<()> {
    // Only register the actual weather risk function (remove add_numbers)
    m.add_function(wrap_pyfunction!(calculate_weather_risk, m)?)?;
    Ok(())
}

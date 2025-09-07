import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from datetime import datetime

def plot_risk_over_time(risks, dates):
    """Plot risk trends over time using Rust-calculated risks"""
    plt.figure(figsize=(12, 6))
    plt.plot(dates, risks, alpha=0.7, linewidth=2)
    plt.fill_between(dates, risks, alpha=0.3)
    plt.title('Weather Risk Over Time')
    plt.xlabel('Date')
    plt.ylabel('Risk Score')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('risk_over_time.png')
    plt.show()

def plot_risk_by_weather_type(weather_risks):
    """Plot risk distribution by weather type"""
    plt.figure(figsize=(10, 6))
    weather_types = list(weather_risks.keys())
    risk_values = list(weather_risks.values())
    
    plt.bar(weather_types, risk_values, alpha=0.7)
    plt.title('Average Risk by Weather Type')
    plt.xlabel('Weather Type')
    plt.ylabel('Average Risk Score')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('risk_by_weather.png')
    plt.show()
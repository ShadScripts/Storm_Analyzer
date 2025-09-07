from database import create_database, get_connection
import pandas as pd
import rust_engine
from visualize import plot_risk_over_time, plot_risk_by_weather_type
from datetime import datetime

def calculate_risks_with_rust():
    """Calculate risks for all weather data using Rust"""
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM weather_events ORDER BY date", conn)
    
    risks = []
    for _, row in df.iterrows():
        risk = rust_engine.calculate_weather_risk(
            row['precipitation'],
            row['temp_max'],
            row['temp_min'],
            row['wind'],
            row['weather']
        )
        risks.append(risk)
    
    df['risk'] = risks  # Add risk column to DataFrame
    conn.close()
    return df

def main():
    """Main function that runs the entire project."""
    print("Storm Risk Analyzer")
    print("=" * 40)
    
    print("Setting up the database...")
    create_database()
    
    print("Calculating risks using Rust engine...")
    df = calculate_risks_with_rust()
    
    print("Generating visualizations...")
    
    # Prepare data for visualizations
    dates = [datetime.strptime(d, '%Y-%m-%d') for d in df['date']]
    weather_risks = df.groupby('weather')['risk'].mean().to_dict()
    
    # Use your visualization functions
    plot_risk_over_time(df['risk'].tolist(), dates)
    plot_risk_by_weather_type(weather_risks)
    
    # Print some statistics
    print("Risk Analysis Summary:")
    print(f"   Total days analyzed: {len(df)}")
    print(f"   Average risk: {df['risk'].mean():.2f}")
    print(f"   Highest risk: {df['risk'].max():.2f}")
    print(f"   Lowest risk: {df['risk'].min():.2f}")
    print(f"   Most risky weather: {max(weather_risks, key=weather_risks.get)}")
    
    print("Analysis complete! Check the generated charts:")
    print("   - risk_over_time.png")
    print("   - risk_by_weather.png")

if __name__ == "__main__":
    main()
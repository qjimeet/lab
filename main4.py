# Required Packages: pandas
# Install via: pip install pandas

import pandas as pd

def main():
    # Step 1: Download/Access the real data for the year 2013
    url = "https://www1.ncdc.noaa.gov/pub/data/ghcn/daily/by_year/2013.csv.gz"
    print("Fetching 2013 weather data (this may take a moment)...")
    cols = ['STATION', 'DATE', 'ELEMENT', 'VALUE', 'MFLAG', 'QFLAG', 'SFLAG', 'TIME']
    
    # Step 2: Read the data, filtering for only 'SNOW' (Snowfall) elements
    # Since the file is large, we use an iterator to read it in chunks
    df_iter = pd.read_csv(url, compression='gzip', names=cols, iterator=True, chunksize=100000)
    snow_data = pd.concat([chunk[chunk['ELEMENT'] == 'SNOW'] for chunk in df_iter])
    
    # Step 3: Find the maximum value
    max_row = snow_data.loc[snow_data['VALUE'].idxmax()]
    
    # Step 4: Display the Result
    station_id = max_row['STATION']
    date_raw = str(max_row['DATE'])
    
    # Format date YYYYMMDD to YYYY-MM-DD
    formatted_date = f"{date_raw[:4]}-{date_raw[4:6]}-{date_raw[6:]}"
    max_snow_mm = max_row['VALUE']
    max_snow_inches = max_snow_mm * 0.0393701 # Convert mm to inches
    
    print("\n" + "="*30)
    print("MAXIMUM SNOWFALL FOUND (2013)")
    print("="*30)
    print(f"Station ID: {station_id}")
    print(f"Date: {formatted_date}")
    print(f"Snowfall: {max_snow_mm} mm (~{max_snow_inches:.2f} inches)")
    print("="*30)

if __name__ == "__main__":
    main()
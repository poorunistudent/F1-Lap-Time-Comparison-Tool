#Australian Grand Prix, 2025

import fastf1 as ff1
import matplotlib.pyplot as plt
from datetime import datetime


ff1.Cache.enable_cache('cache')

session = ff1.get_session(2025, 'Australia', 'Q')
session.load()

# all drivers in this session
print(f"\n=== ALL DRIVERS IN 2025 QUALIFYING ===")
all_drivers = session.laps['Driver'].unique()
print("Driver codes:", sorted(all_drivers))

driver_1 = input("Choose driver 1: ").upper().strip()
driver_2 = input("Choose driver 2: ").upper().strip()

def who_won_finder(driver_1, driver_2):
    # Get laps for both drivers
    laps_driver1 = session.laps.pick_driver(driver_1)
    laps_driver2 = session.laps.pick_driver(driver_2)

    print(f"\n LAP COUNT:")
    print(f"{driver_1} completed {len(laps_driver1)} laps")
    print(f"{driver_2} completed {len(laps_driver2)} laps")

    # Find each driver's fastest lap
    fastest_driver1 = laps_driver1.pick_fastest()
    fastest_driver2 = laps_driver2.pick_fastest()

    print(f"\n FASTEST LAPS:")
    print(f"{driver_1}'s fastest lap: {fastest_driver1['LapTime']}")
    print(f"{driver_2}'s fastest lap: {fastest_driver2['LapTime']}")

    # Calculate who was faster
    time_diff = fastest_driver1['LapTime'] - fastest_driver2['LapTime']
    
    if time_diff.total_seconds() > 0:
        return f" {driver_2} was faster by {time_diff}!"
    else:
        return f" {driver_1} was faster by {-time_diff}!"

# Call the function
print(f"\n ANALYZING {driver_1} vs {driver_2}...")
result = who_won_finder(driver_1, driver_2)
print(f"\n=== RESULT ===")
print(result)



from listings.utils import haversine


ahmedabad = (23.0225, 72.5714)
vadodara = (22.3072, 73.1812)

distance = haversine(*ahmedabad, *vadodara)
print(f"Ahmedabad to Vadodara: {distance:.1f} km")
assert 95 <= distance <= 115, "Expected a distance between 95 and 115 km."
print("PASS: city-to-city distance is within the expected range.")

same_point_distance = haversine(*ahmedabad, *ahmedabad)
print(f"Ahmedabad to itself: {same_point_distance:.1f} km")
assert same_point_distance == 0, "Expected the same point to have zero distance."
print("PASS: distance from a point to itself is 0 km.")

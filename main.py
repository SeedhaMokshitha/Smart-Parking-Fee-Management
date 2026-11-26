from datetime import datetime, timedelta
import math

# Parking rates per hour
RATES = {
    "bike": 10,
    "car": 30,
    "suv": 40
}

# Maximum parking charge per 24 hours
DAILY_LIMITS = {
    "bike": 100,
    "car": 300,
    "suv": 400
}

OVERNIGHT_CHARGE = 50
PENALTY = 100


def calculate_parking_fee(entry_time, exit_time, vehicle_type):
    # Validate vehicle category
    vehicle_type = vehicle_type.lower()

    if vehicle_type not in RATES:
        return None, "Invalid vehicle category!"

    # Validate time format
    try:
        entry = datetime.strptime(entry_time, "%H:%M")
        exit_time_obj = datetime.strptime(exit_time, "%H:%M")
    except ValueError:
        return None, "Invalid time format! Use HH:MM."

    # Handle overnight parking
    if exit_time_obj <= entry:
        exit_time_obj += timedelta(days=1)

    # Calculate duration
    duration = exit_time_obj - entry
    total_minutes = duration.total_seconds() / 60

    # Calculate billable hours
    hours = math.ceil(total_minutes / 60)

    rate = RATES[vehicle_type]
    daily_limit = DAILY_LIMITS[vehicle_type]

    # Calculate base parking fee
    base_fee = hours * rate

    # Apply daily limit for every 24-hour block
    full_days = hours // 24
    remaining_hours = hours % 24

    base_fee = (full_days * daily_limit) + min(
        remaining_hours * rate, daily_limit
    )

    # Overnight charge
    overnight = (
        entry.hour >= 22
        or exit_time_obj.hour < 6
        or exit_time_obj.date() > entry.date()
    )

    overnight_fee = OVERNIGHT_CHARGE if overnight else 0

    # Penalty for parking beyond 24 hours
    penalty_fee = PENALTY if hours > 24 else 0

    total_fee = base_fee + overnight_fee + penalty_fee

    return total_fee, {
        "vehicle": vehicle_type,
        "hours": hours,
        "base_fee": base_fee,
        "overnight_fee": overnight_fee,
        "penalty_fee": penalty_fee,
        "total_fee": total_fee
    }


# Main program
print("===== SMART PARKING FEE MANAGEMENT =====")

vehicle = input("Enter vehicle type (bike/car/suv): ")
entry = input("Enter entry time (HH:MM): ")
exit_time = input("Enter exit time (HH:MM): ")

fee, result = calculate_parking_fee(entry, exit_time, vehicle)

if fee is None:
    print(result)
else:
    print("\n===== PARKING BILL =====")
    print("Vehicle Type :", result["vehicle"].upper())
    print("Parking Hours:", result["hours"])
    print("Base Fee    : Rs.", result["base_fee"])
    print("Overnight Fee: Rs.", result["overnight_fee"])
    print("Penalty Fee  : Rs.", result["penalty_fee"])
    print("-----------------------------")
    print("Total Fee   : Rs.", result["total_fee"])

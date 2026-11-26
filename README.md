# Smart-Parking-Fee-Management
# Case Study 2

## Smart Parking Fee Management

### 1. Problem Statement
Develop a Python program to calculate parking charges based on vehicle type, entry time, exit time, parking duration, overnight parking, daily limits, and penalty conditions. The program validates the given inputs and displays the final parking bill.

### 2. Objectives
- Calculate parking duration using entry and exit times.
- Identify vehicle categories and their parking rates.
- Calculate the parking fee.
- Apply overnight charges.
- Apply daily parking limits.
- Apply penalty charges for parking beyond 24 hours.
- Validate input time format and vehicle category.

### 3. Assumptions
- Vehicle types are Bike, Car, and SUV.
- Time is entered in 24-hour format (`HH:MM`).
- If exit time is earlier than or equal to entry time, it is considered the next day.
- Every started hour is charged as a full hour.
- Overnight parking charge is ₹50.
- Parking beyond 24 hours incurs a ₹100 penalty.
- Daily limits are applied to each 24-hour billing block.

| Vehicle | Rate per hour | Daily limit |
|---|---:|---:|
| Bike | ₹10 | ₹100 |
| Car | ₹30 | ₹300 |
| SUV | ₹40 | ₹400 |

### 4. Algorithm
1. Start the program.
2. Enter vehicle type.
3. Enter entry time and exit time.
4. Validate the vehicle type.
5. Validate the time format.
6. Calculate the parking duration.
7. Calculate billable hours by rounding up.
8. Calculate the base parking fee.
9. Apply the daily limit.
10. Check overnight parking and add the overnight charge if applicable.
11. Check parking duration and apply penalty if it exceeds 24 hours.
12. Calculate the total fee.
13. Display the parking bill.
14. Stop.

### 5. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Enter vehicle type/]
    B --> C[/Enter entry and exit times/]
    C --> D{Valid vehicle type?}
    D -- No --> E[Display invalid vehicle]
    E --> Z([Stop])
    D -- Yes --> F{Valid time format?}
    F -- No --> G[Display time error]
    G --> Z
    F -- Yes --> H[Calculate parking duration]
    H --> I[Calculate billable hours]
    I --> J[Calculate base fee]
    J --> K{Overnight parking?}
    K -- Yes --> L[Add overnight charge]
    K -- No --> M[Continue]
    L --> M
    M --> N{Parking exceeds 24 hours?}
    N -- Yes --> O[Add penalty]
    N -- No --> P[Continue]
    O --> P
    P --> Q[Calculate total fee]
    Q --> R[/Display parking bill/]
    R --> Z([Stop])
```

### 6. Pseudocode

```text
START

INPUT vehicle_type
INPUT entry_time
INPUT exit_time

IF vehicle_type is invalid
    DISPLAY error
ELSE
    VALIDATE time format

    IF time is invalid
        DISPLAY error
    ELSE
        IF exit_time <= entry_time
            ADD one day to exit time
        END IF

        CALCULATE parking duration
        ROUND hours upward

        CALCULATE base fee
        APPLY daily limit

        IF overnight parking
            ADD overnight fee
        END IF

        IF duration exceeds 24 hours
            ADD penalty
        END IF

        CALCULATE total fee
        DISPLAY parking bill
    END IF
END IF

STOP
```

### 7. Python Source Code

See `smart_parking.py` in this folder.

### 8. Test Cases

| Test | Vehicle | Entry | Exit | Expected result |
|---|---|---|---|---|
| 1 | Bike | 09:00 | 10:00 | ₹10 |
| 2 | Car | 09:00 | 11:00 | ₹60 |
| 3 | SUV | 10:00 | 12:00 | ₹80 |
| 4 | Car | 21:00 | 23:00 | ₹110 |
| 5 | Bike | 23:00 | 01:00 | ₹70 |
| 6 | Car | 08:00 | 09:00 | ₹30 |
| 7 | Bus | 09:00 | 10:00 | Invalid vehicle |
| 8 | Car | 9 AM | 10 AM | Invalid time format |
| 9 | SUV | 08:00 | 08:00 | 24 hours; daily limit and penalty |
| 10 | Bike | 10:00 | 10:30 | ₹10 |

### 9. Sample Output

```text
===== SMART PARKING FEE MANAGEMENT =====
Enter vehicle type (bike/car/suv): car
Enter entry time (HH:MM): 09:00
Enter exit time (HH:MM): 11:00

===== PARKING BILL =====
Vehicle Type : CAR
Parking Hours: 2
Base Fee    : Rs. 60
Overnight Fee: Rs. 0
Penalty Fee  : Rs. 0
-----------------------------
Total Fee   : Rs. 60
```

### 10. Conclusion

The Smart Parking Fee Management program calculates parking charges based on vehicle category, parking duration, overnight charges, daily limits, and penalty rules. It validates the inputs and displays a clear parking bill. This project demonstrates the use of basic Python programming concepts in a real-world parking management application.

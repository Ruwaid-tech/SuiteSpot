"""
SuiteSpot (HotelEngine) - Offline Python OOP Data Seeder
Run: python3 seed_generator.py
Generates sample_data.json with properties, rooms, menu items, and reservations.
"""

import json
from datetime import date, timedelta


class Property:
    def __init__(self, prop_id, name, location):
        self.id = prop_id
        self.name = name
        self.location = location


class Room:
    def __init__(self, room_id, property_id, room_type, base_price):
        self.id = room_id
        self.property_id = property_id
        self.type = room_type
        self.basePrice = base_price


class MenuItem:
    def __init__(self, item_id, name, category, price):
        self.id = item_id
        self.name = name
        self.category = category
        self.price = price


class Reservation:
    def __init__(
        self,
        res_id,
        property_id,
        room_id,
        guest_name,
        check_in,
        check_out,
        nights,
        room_rate,
        status="Booked",
        id_uploaded=False,
        card_blocked=False,
        requested_type=None,
    ):
        self.id = res_id
        self.propertyId = property_id
        self.roomId = room_id
        self.requestedType = requested_type
        self.guestName = guest_name
        self.checkIn = check_in
        self.checkOut = check_out
        self.nights = nights
        self.roomRate = room_rate
        self.foodCharges = 0
        self.extraCharges = 0
        self.idUploaded = id_uploaded
        self.cardBlocked = card_blocked
        self.holdAmount = 100
        self.status = status


def generate_seed_data(output_path="sample_data.json"):
    today = date.today()

    properties = [
        Property("P1", "SuiteSpot Downtown", "Bengaluru Central"),
        Property("P2", "SuiteSpot Airport", "Devanahalli Terminal"),
        Property("P3", "SuiteSpot Resort", "Nandi Hills Retreat"),
    ]

    rooms = []
    reservations = []
    demo_guests = ["Aarav Mehta", "Priya Nair", "Kabir Sharma", "Ananya Rao"]

    # 6 rooms per property, 4 pre-booked today (67% occupancy -> 1 booking triggers >80% surge)
    for prop in properties:
        for i in range(1, 7):
            room_type = "Deluxe King" if i <= 3 else "Executive Suite"
            base_price = 150 if i <= 3 else 250
            room_id = f"{prop.id}-R{100 + i}"
            rooms.append(Room(room_id, prop.id, room_type, base_price))

            if i <= 4:
                stay_nights = 2 if i % 2 == 0 else 1
                reservations.append(
                    Reservation(
                        res_id=f"RES-{prop.id}-{100 + i}",
                        property_id=prop.id,
                        room_id=room_id,
                        guest_name=demo_guests[i - 1],
                        check_in=str(today),
                        check_out=str(today + timedelta(days=stay_nights)),
                        nights=stay_nights,
                        room_rate=base_price,
                        status="CheckedIn" if i <= 2 else "Booked",
                        id_uploaded=True,
                        card_blocked=True,
                    )
                )

    # Pending booking awaiting receptionist room assignment
    reservations.insert(
        0,
        Reservation(
            res_id="RES-P1-PENDING",
            property_id="P1",
            room_id=None,
            guest_name="Meera Iyer",
            check_in=str(today + timedelta(days=1)),
            check_out=str(today + timedelta(days=3)),
            nights=2,
            room_rate=250,
            status="Pending",
            id_uploaded=False,
            card_blocked=False,
            requested_type="Executive Suite",
        ),
    )

    menu = [
        MenuItem("M1", "Club Sandwich", "Food", 18),
        MenuItem("M2", "Grilled Atlantic Salmon", "Food", 32),
        MenuItem("M3", "Truffle Parmesan Fries", "Food", 12),
        MenuItem("M4", "Smoked Old Fashioned", "Drink", 15),
        MenuItem("M5", "Double Espresso", "Drink", 6),
    ]

    data = {
        "properties": [p.__dict__ for p in properties],
        "rooms": [r.__dict__ for r in rooms],
        "menu": [m.__dict__ for m in menu],
        "reservations": [res.__dict__ for res in reservations],
        "preferences": [],
        "serviceRequests": [
            {
                "id": "SRV-101",
                "propertyId": "P1",
                "roomId": "P1-R101",
                "guestName": "Aarav Mehta",
                "type": "Room Service",
                "details": "Club Sandwich ($18)",
                "status": "Pending",
            }
        ],
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print(
        f"Generated {output_path}: {len(properties)} properties, "
        f"{len(rooms)} rooms, {len(reservations)} reservations."
    )


if __name__ == "__main__":
    generate_seed_data()

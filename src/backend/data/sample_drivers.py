"""Demonstration cab drivers and fare helpers.

These drivers are sample records only. No real cab service is connected.
"""

CAB_TYPES = ["Mini", "Sedan", "SUV", "Shared Ride"]

BASE_FARES = {
    "Mini": 120,
    "Sedan": 200,
    "SUV": 280,
    "Shared Ride": 70,
}

ETA_MINUTES = {
    "Mini": 6,
    "Sedan": 8,
    "SUV": 10,
    "Shared Ride": 12,
}

SAMPLE_DRIVERS = [
    {
        "name": "Demo Driver A",
        "vehicle": "Sample sedan • MP 00 AB 1001",
        "rating": 4.7,
        "cab_type": "Sedan",
    },
    {
        "name": "Demo Driver B",
        "vehicle": "Sample mini • MP 00 AB 1002",
        "rating": 4.5,
        "cab_type": "Mini",
    },
    {
        "name": "Demo Driver C",
        "vehicle": "Sample SUV • MP 00 AB 1003",
        "rating": 4.8,
        "cab_type": "SUV",
    },
    {
        "name": "Demo Driver D",
        "vehicle": "Sample shared cab • MP 00 AB 1004",
        "rating": 4.4,
        "cab_type": "Shared Ride",
    },
]


def drivers_for(cab_type):
    """Return sample drivers that match the chosen cab type."""
    return [driver for driver in SAMPLE_DRIVERS if driver["cab_type"] == cab_type]


def estimate_fare(cab_type):
    """Return a demonstration fare for the selected cab type."""
    return BASE_FARES.get(cab_type, 150)


def estimate_eta(cab_type):
    """Return a demonstration arrival time in minutes."""
    return ETA_MINUTES.get(cab_type, 8)

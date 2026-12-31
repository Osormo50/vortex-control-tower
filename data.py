import numpy as np

APP_NAME = "VORTEX CONTROL TOWER"
VERSION = "1.0"
RFQ_ID = "RFQ-2024-017"
PREFERRED_MIN = 95
APPROVED_MIN = 85
REVIEW_MIN = 50

bid_suppliers = ["Bajio Motores","Great Lakes Drivetrain","Rheinwerk Antrieb"]
bid_parts = ["Bracket","Hose","Clip","Pump"]

bid_tab = np.array([
    [12.40, 8.75, 3.20, 45.00],
    [11.95, 9.10, 3.05, 47.50],
    [12.80, 8.60, 3.35, 44.25]
]
)

incumbent_prices = [12.60, 8.90, 3.10, 46.00]
annual_volumes = [20000, 15000, 50000, 8000]

supplier_kpis = {
    "Kanto Powertrain Co.":(82.7, 280.2),
    "Bajio Motores S.A. de C.V.":(83.8, 177.7),
    "Norte Seating S.A. de C.V.":(76.9, 135.7),
    "Torino Freni S.p.A.":(85.2, 83.6),
    "Formosa Microchips":(35.2, 23.5),
    "Sakura Tire Corp.":(92.6, 10.4)
}


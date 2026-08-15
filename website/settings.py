DB_NAME = "database.db"
DB_SECRET_KEY = "21p#PKI%RfVHC7NS"

RESIDENCY_OPTIONS = ["Umbrella Program"] + sorted([
    "Anesthesiology",
    "Dermatology",
    "Emergency Medicine",
    "ENT",
    "Family Medicine",
    "General Surgery",
    "Internal Medicine",
    "Interventional Radiology",
    "Med-Peds",
    "Neurology",
    "Neurosurgery",
    "OB-GYN",
    "Ophthalmology",
    "Orthopedic Surgery",
    "Pathology",
    "Pediatrics",
    "Plastic Surgery",
    "PM&R",
    "Psychiatry",
    "Radiation Oncology",
    "Radiology",
    "Surgery",
    "Urology",
]) + ["Other"]

PROGRAM_TYPES = [
	"PSTP",
	"StARR",
	"Research Categorical",
	"Fellowship",
	"Other"
]

REGIONS = {
    # New England
    "CT": "New England",
    "ME": "New England",
    "MA": "New England",
    "NH": "New England",
    "RI": "New England",
    "VT": "New England",

    # Middle Atlantic
    "NJ": "Middle Atlantic",
    "NY": "Middle Atlantic",
    "PA": "Middle Atlantic",

    # East North Central
    "IL": "East North Central",
    "IN": "East North Central",
    "MI": "East North Central",
    "OH": "East North Central",
    "WI": "East North Central",

    # West North Central
    "IA": "West North Central",
    "KS": "West North Central",
    "MN": "West North Central",
    "MO": "West North Central",
    "NE": "West North Central",
    "ND": "West North Central",
    "SD": "West North Central",

    # South Atlantic
    "DE": "South Atlantic",
    "DC": "South Atlantic",
    "FL": "South Atlantic",
    "GA": "South Atlantic",
    "MD": "South Atlantic",
    "NC": "South Atlantic",
    "SC": "South Atlantic",
    "VA": "South Atlantic",
    "WV": "South Atlantic",
	"PR": "South Atlantic",

    # East South Central
    "AL": "East South Central",
    "KY": "East South Central",
    "MS": "East South Central",
    "TN": "East South Central",

    # West South Central
    "AR": "West South Central",
    "LA": "West South Central",
    "OK": "West South Central",
    "TX": "West South Central",

    # Mountain
    "AZ": "Mountain",
    "CO": "Mountain",
    "ID": "Mountain",
    "MT": "Mountain",
    "NV": "Mountain",
    "NM": "Mountain",
    "UT": "Mountain",
    "WY": "Mountain",

    # Pacific
    "AK": "Pacific",
    "CA": "Pacific",
    "HI": "Pacific",
    "OR": "Pacific",
    "WA": "Pacific",
}

STATES = {
    "Alabama": "AL",
    "Alaska": "AK",
    "Arizona": "AZ",
    "Arkansas": "AR",
    "California": "CA",
    "Colorado": "CO",
    "Connecticut": "CT",
    "Delaware": "DE",
    "District of Columbia": "DC",
    "Florida": "FL",
    "Georgia": "GA",
    "Hawaii": "HI",
    "Idaho": "ID",
    "Illinois": "IL",
    "Indiana": "IN",
    "Iowa": "IA",
    "Kansas": "KS",
    "Kentucky": "KY",
    "Louisiana": "LA",
    "Maine": "ME",
    "Maryland": "MD",
    "Massachusetts": "MA",
    "Michigan": "MI",
    "Minnesota": "MN",
    "Mississippi": "MS",
    "Missouri": "MO",
    "Montana": "MT",
    "Nebraska": "NE",
    "Nevada": "NV",
    "New Hampshire": "NH",
    "New Jersey": "NJ",
    "New Mexico": "NM",
    "New York": "NY",
    "North Carolina": "NC",
    "North Dakota": "ND",
    "Ohio": "OH",
    "Oklahoma": "OK",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Puerto Rico": "PR",
    "Rhode Island": "RI",
    "South Carolina": "SC",
    "South Dakota": "SD",
    "Tennessee": "TN",
    "Texas": "TX",
    "Utah": "UT",
    "Vermont": "VT",
    "Virginia": "VA",
    "Washington": "WA",
    "West Virginia": "WV",
    "Wisconsin": "WI",
    "Wyoming": "WY",
}

STATES_INVERSE = {value: key for key, value in STATES.items()}
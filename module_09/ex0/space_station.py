from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 38)

    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=12,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2024-10-20",  # type: ignore
            is_operational=True,
        )
        print("Valid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"Last maintenance: {station.last_maintenance}")
        status = "Operational" if station.is_operational else "Non-Operational"
        print(f"Status: {status}")

    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])

    print("\n" + "=" * 38)
    print("Expected validation error:")

    try:
        SpaceStation(
            station_id="ISS002",
            name="Invalid Station",
            crew_size=25,
            power_level=80.0,
            oxygen_level=90.0,
            last_maintenance="2024-01-15 08:00:00",  # type: ignore
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()

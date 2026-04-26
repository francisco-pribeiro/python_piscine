from datetime import datetime
from enum import Enum
from typing import List

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_mission_rules(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        has_command = any(
            m.rank in (Rank.commander, Rank.captain) for m in self.crew
        )
        if not has_command:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        if self.duration_days > 365:
            experienced = sum(
                1 for m in self.crew if m.years_experience >= 5
            )
            ratio = experienced / len(self.crew)
            if ratio < 0.5:
                raise ValueError(
                    "Long missions (> 365 days) need 50% "
                    "experienced crew (5+ years)"
                )

        inactive = [m.name for m in self.crew if not m.is_active]
        if inactive:
            raise ValueError("All crew members must be active")

        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 38)

    try:
        crew = [
            CrewMember(
                member_id="CM001",
                name="Justin Bieber",
                rank=Rank.commander,
                age=35,
                specialization="Cooking",
                years_experience=6,
            ),
            CrewMember(
                member_id="CM002",
                name="DJ Khaled",
                rank=Rank.lieutenant,
                age=28,
                specialization="Winning",
                years_experience=12,
            ),
            CrewMember(
                member_id="CM003",
                name="Miley Cyrus",
                rank=Rank.officer,
                age=30,
                specialization="Engineering",
                years_experience=5,
            ),
        ]

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2024-09-01 08:00:00",  # type: ignore
            duration_days=900,
            crew=crew,
            budget_millions=2500.0,
        )

        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for member in mission.crew:
            print(
                f"- {member.name} ({member.rank.value})"
                f" - {member.specialization}"
            )

    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])

    print("\n" + "=" * 38)
    print("Expected validation error:")

    try:
        invalid_crew = [
            CrewMember(
                member_id="CM010",
                name="Bob Jones",
                rank=Rank.commander,
                age=25,
                specialization="Science",
                years_experience=2,
            ),
        ]
        SpaceMission(
            mission_id="AM2024_BAD",
            mission_name="Invalid Mission",
            destination="Jupiter",
            launch_date="2024-10-01T08:00:00",  # type: ignore
            duration_days=200,
            crew=invalid_crew,
            budget_millions=500.0,
        )
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()

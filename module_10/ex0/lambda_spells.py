def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f'* {s} *', spells))


def mage_stats(mages: list[dict]) -> dict:
    powers = list(map(lambda m: m['power'], mages))
    return {
        'max_power': max(powers),
        'min_power': min(powers),
        'avg_power': round(sum(powers) / len(powers), 2),
    }


if __name__ == '__main__':
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'divination'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'combat'},
        {'name': 'Shadow Cloak', 'power': 78, 'type': 'stealth'},
    ]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    first = sorted_artifacts[0]
    second = sorted_artifacts[1]
    print(
        f"{first['name']} ({first['power']} power)"
        f" comes before"
        f" {second['name']} ({second['power']} power)"
    )

    spells = ['fireball', 'heal', 'shield']
    print("\nTesting spell transformer...")
    transformed = spell_transformer(spells)
    print(' '.join(transformed))

    mages = [
        {'name': 'Riley', 'power': 86, 'element': 'lightning'},
        {'name': 'Storm', 'power': 89, 'element': 'fire'},
        {'name': 'Storm', 'power': 90, 'element': 'shadow'}
    ]
    print("\nTesting power filter...")
    filtered_powers = power_filter(mages, 80)
    for mage in filtered_powers:
        print(mage['name'], end=', ')
    print()

    print("\nTesting mage stats...")
    stats = mage_stats(mages)
    print(stats)

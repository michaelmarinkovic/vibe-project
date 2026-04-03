#!/usr/bin/env python3
"""Jednoduchý program pro přepínání mezi tóninami a zobrazení navazujících akordů."""

from __future__ import annotations

CHROMATIC = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MAJOR_STEPS = [0, 2, 4, 5, 7, 9, 11]
ROMAN = ["I", "ii", "iii", "IV", "V", "vi", "vii°"]
QUALITY = ["", "m", "m", "", "", "m", "dim"]
SECONDARY_LABELS = ["V/ii", "V/iii", "V/IV", "V/V", "V/vi"]
TARGET_DEGREES = [1, 2, 3, 4, 5]


def major_scale(key: str) -> list[str]:
    """Vrátí tóny durové stupnice."""
    if key not in CHROMATIC:
        raise ValueError(f"Neznámá tónina: {key}")

    root_index = CHROMATIC.index(key)
    return [CHROMATIC[(root_index + step) % 12] for step in MAJOR_STEPS]


def triads_for_key(key: str) -> list[tuple[str, str]]:
    """Vrátí diatonické trojzvuky pro durovou tóninu."""
    scale = major_scale(key)
    return [(ROMAN[i], f"{scale[i]}{QUALITY[i]}") for i in range(7)]


def secondary_dominants_for_key(key: str) -> list[tuple[str, str, str]]:
    """Vrátí dominanty k vybraným stupňům (V/x) v durové tónině."""
    scale = major_scale(key)
    result: list[tuple[str, str, str]] = []

    for label, degree_idx in zip(SECONDARY_LABELS, TARGET_DEGREES):
        target_chord = f"{scale[degree_idx]}{QUALITY[degree_idx]}"
        target_root = scale[degree_idx]
        target_root_idx = CHROMATIC.index(target_root)
        dominant_root = CHROMATIC[(target_root_idx + 7) % 12]
        dominant_chord = f"{dominant_root}"
        result.append((label, dominant_chord, target_chord))

    return result


def print_key_overview(key: str) -> None:
    scale = major_scale(key)
    triads = triads_for_key(key)
    secondaries = secondary_dominants_for_key(key)

    print("\n" + "=" * 60)
    print(f"TÓNINA: {key} dur")
    print("Stupnice:", " - ".join(scale))

    print("\nDiatonické akordy:")
    for roman, chord in triads:
        print(f"  {roman:<5} {chord}")

    print("\nSecondary dominanty (dominanty k diatonickým akordům):")
    for label, dominant, resolves_to in secondaries:
        print(f"  {label:<6} {dominant:<3}  ->  {resolves_to}")
    print("=" * 60)


def choose_key() -> str:
    print("Dostupné durové tóniny:")
    print(", ".join(CHROMATIC))
    while True:
        key = input("\nVyber tóninu (např. G, C, D#): ").strip().upper()
        if key in CHROMATIC:
            return key
        print("Neplatná tónina. Zkus to znovu.")


def main() -> None:
    print("Program pro přepínání mezi tóninami a navazujícími akordy")
    print("Pro ukončení napiš 'konec'.")

    current_key = "G"
    print_key_overview(current_key)

    while True:
        raw = input("\nNová tónina (Enter = vybrat menu, konec = ukončit): ").strip()
        if raw.lower() == "konec":
            print("Hotovo.")
            break

        if raw == "":
            current_key = choose_key()
        else:
            current_key = raw.upper()
            if current_key not in CHROMATIC:
                print("Neplatná tónina, otevřu výběr.")
                current_key = choose_key()

        print_key_overview(current_key)


if __name__ == "__main__":
    main()

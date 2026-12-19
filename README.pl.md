![RGL Power Manager](docs/banner.svg)

# RGL Power Manager

[English](README.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Polityka oceny gotowości do uśpienia: ciągły okres bezczynności, blokady prac, nieznane sygnały i weryfikacja wybudzania.

![Workflow](docs/flow.svg)

## Uruchomienie

Python 3.9+, biblioteka standardowa.

    git clone https://github.com/RGL-Ai-Lab/RGL-Power-Manager.git
    cd RGL-Power-Manager
    python3 power_policy.py examples/idle.json

## Ograniczenia

Wyłącznie polityka. Nie wykrywa procesów, nie usypia komputera i nie testuje WoL. Dostawca danych odpowiada za świeżość i kompletność obserwacji. Gotowość do oceny nie jest zgodą na uśpienie.

## Testy

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

![RGL Power Manager](docs/banner.svg)

# RGL Power Manager

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Advisory suspend-readiness policy derived from RGL Smart Power Manager's continuous idle period and fail-closed guards.

![Workflow](docs/flow.svg)

## Quick start

Python 3.9+; standard library.

    git clone https://github.com/RGL-Ai-Lab/RGL-Power-Manager.git
    cd RGL-Power-Manager
    python3 power_policy.py examples/idle.json

## Scope and limitations

Policy only. No process detection, systemd inhibitor, suspend, WoL or wake qualification. Caller provides verified and fresh observations. A READY_FOR_REVIEW result never authorizes suspension.

## Tests

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

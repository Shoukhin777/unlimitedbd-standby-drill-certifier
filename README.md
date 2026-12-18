# Standby Drill Certifier

Validate an isolated standby handoff drill against monotonic role events, verified recovery evidence and explicit non-production constraints.

**Created and owned by Shoukhin.** An independent, portable community implementation inspired by UnlimitedBD AI V7.

## Usage

Python 3.10 or later; no third-party Python dependencies.

    python tool.py example.json
    python -m unittest -v

The command reads a bounded local JSON document, prints a JSON result and exits with status 0 for a valid evaluation (including a valid negative result). Invalid input exits with status 2. No external process, remote service or production deployment is modified.

## Input and output

See [example.json](example.json) for the synthetic input contract, [core.py](core.py) for its exact validation and decision rules, and [cases.json](cases.json) for additional successful and rejected examples. Identifiers are bounded portable labels, booleans use JSON true/false, and time-based contracts use integer seconds. The example is synthetic, not a measurement of a live system.

## Design provenance

V7 heartbeat and validate_transfer verification of standby monitoring and return to the primary; generalized as a non-production drill contract. This community edition generalizes that mechanism without including any private deployment configuration, data, credentials, or runtime state.

## Limitations

Does not certify real production failover or recommend promotion. The operator must verify event authenticity, fencing and live recovery separately. A successful evaluation is neither a deployment acceptance certificate nor authorization for external actions.

## Tests

The test suite exercises valid and invalid contracts, CLI behavior and fail-closed cases using synthetic inputs. CI is configured for Linux and Windows on Python 3.10 and 3.13.

## License

MIT. #DisasterRecovery #Failover #Drill #Evidence #Resilience #Python #OpenSource #UnlimitedbdLabs

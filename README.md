# Zeldslayer Keycap Studio (ZKS)

Experimental geometric engine for custom keycap design. Imported baseline: ZKS v2.7 candidate 5f (motor v0.6). This is not a production-ready app.

## Status

- 292 ordinary tests and 13 separately executed diagnostics in the historical candidate.
- Three benchmarks covering 29 cases. Historical validation is distinct from new GitHub Actions evidence.
- SVG master, GEOS analysis and independent mathematical reference are separate. Guard `valid` / `outside` does not certify analysis correspondence. Production export remains blocked; no GUI.
- Q24 remains partial; residual audit 4B.2b.5g.1 not started in this migration.

Read [public import and validation policy](PUBLICATION.md), [audit](AUDITORIA-RAMA-CUADRATICA-v2.7.md), [adversarial matrix](MATRIZ-ADVERSARIAL-v2.7.md) and [specification](ESPECIFICACION.md). Historical documents may use the former project name and refer to files intentionally not published.

## CI

GitHub Actions runs Linux and Windows with separate historical pinned and current stable dependency profiles. Both run `pip check`, ordinary tests, separate diagnostics, and all three benchmarks against the recorded non-timing columns. The latest compatibility profile is not a replacement for a validated baseline until reviewed. Reports are retained as Actions artifacts.

From `motor/`, install the appropriate historical requirements file in an isolated environment, or use the CI workflow for the current profile. To run the full audit from the repository root after dependencies are installed:

```sh
python ci/check_baseline.py
python ci/run_audit.py
```

MIT for original published material. Third-party dependencies and marks retain their own licenses; external GMK images, font files and glyph outlines are not distributed here.

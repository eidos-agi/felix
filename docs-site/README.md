# Felix public docs

Felix's public curriculum is an [Open Knowledge Format v0.2](https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals) bundle rendered by [okflify](https://github.com/eidos-agi/okflify).

## Build

```bash
./scripts/build-docs.sh
```

The version in `VERSION` selects `versions/<version>/` and produces:

- `public/<version>/index.html` — immutable release URL
- `public/index.html` — current release

## Grow the curriculum

1. Copy the current bundle to the next semantic version.
2. Change `VERSION` to that version.
3. Add or revise one concept at a time, with links to the evidence and concepts it depends on.
4. Record the change in the bundle's `log.md` and the project `CHANGELOG.md`.
5. Run `./scripts/build-docs.sh` and inspect the rendered site.
6. Keep older version directories unchanged.

Public bundles contain reusable agent standards only. Owner-specific routes, tasks, notes, credentials, and private maintainer strategy stay outside this repo.

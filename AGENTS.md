# AGENTS.md

Notes for coding agents working in this repository. People should start with `README.md`.

## Checks

- Link tests: `python -m unittest discover -s tests -v` (offline, standard library only)
- Patch whitespace: `git diff --check`

## Files

- `README.md` - the public profile page.
- `assets/` - images the profile page shows.
- `tests/test_readme_links.py` - every link is https, every image has alt text, every relative link resolves. With the sibling repos staged next to this one, links into them must name a branch and a file that exist.

## Rules

- This page is public. Add no contact details, home location or private project names beyond what is already on it.
- Do not add a number to the page unless the linked repo has a check that produces it.
- A link to a private repository is a 404 for readers. Check that a repo is public before linking it, and run the link tests with the sibling repos staged next to this one.

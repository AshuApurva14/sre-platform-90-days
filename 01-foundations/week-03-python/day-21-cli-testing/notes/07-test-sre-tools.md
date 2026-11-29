# Connect pytest to your existing CI/CD knowledge

Eventually GitHub Actions could execute:
- name: Run tests
  run: pytest -v

Conceptually:
Developer
    ↓
git push
    ↓
GitHub Actions
    ↓
pytest
    ↓
┌───────────────┐
↓               ↓
PASS            FAIL
↓               ↓
continue       stop
pipeline       pipeline

That's why Day 21 isn't simply "learn pytest."

It's:
How do I make my automation safe enough to change automatically?
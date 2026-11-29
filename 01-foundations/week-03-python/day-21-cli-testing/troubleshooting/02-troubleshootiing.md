# Troubleshooting Lab B — deliberately break a test

Change:

```python
if value >= 90:    return "CRITICAL"
```

to:

```python
if value > 90:    return "CRITICAL"
```

Run:

```python
python3 pytest -v tests
```

Which test catches the bug?

Hopefully:

```pthon
test_critical_lower_boundary()
```

because:

```
90
```

should be CRITICAL.

This demonstrates why boundary tests matter.
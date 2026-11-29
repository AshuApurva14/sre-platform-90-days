# Learn `pytest`

## Why testing matters to SRE automation


You wrote:

```python

def check_cpu(cpu):    
    if cpu >= 90:        
        return "CRITICAL"    
    if cpu >= 80:        
        return "WARNING"    
    return "OK"
```


You manually test:

```
CPU=50 → OK
CPU=85 → WARNING
CPU=95 → CRITICAL
```

That works when you have three cases.

But imagine:
```
200 functions
800 test scenarios
30 engineers
multiple releases per day
```

Manual testing doesn't scale.

We want:

```
Code change
    ↓
pytest
    ↓
automated tests
    ↓
PASS / FAIL
    ↓
CI/CD decision
```

That's directly relevant to GitHub Actions and Jenkins.

---

## pytest installation

Install pytest in your enviornment.

```python
python -m pip install pytest
```

Check the installtion:

```python
pytest --version
```

## First pytest test

Suppose:

```python
# health.py

def check_cpu(cpu):    
    if cpu >= 90:        
        return "CRITICAL"    
    if cpu >= 80:        
        return "WARNING"    
    return "OK"
```

Create:

```python
# test_health.py

from health import check_cpu

def test_cpu_ok():   
     result = check_cpu(50)    
     assert result == "OK"


```

Run:

```bash
pytest
```

If correct:

```
1 passed
```
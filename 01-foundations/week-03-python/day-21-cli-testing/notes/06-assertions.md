# Understand assert

This:

```
assert result == "OK"
```

means:
```
This condition must be true. If it isn't, the test fails.
```

So:
```
assert check_cpu(50) == "OK"
```

passes.

But:
```
assert check_cpu(50) == "CRITICAL"
```

fails.

That's exactly what we want

## Test exceptions

Remember Day 16?

Suppose your validation function is:

```python

def validate_percentage(value): 

    if value < 0 or value > 100:        
        raise ValueError(
            "Value must be between 0 and 100"
        )

```


We should verify that bad input actually raises the exception.

```python

import pytest
from health import validate_percentage

def test_invalid_percentage():    
    
    with pytest.raises(ValueError):        
        validate_percentage(150)

```

Now your exception handling becomes testable behavior.

Days 16 and 21 just connected.
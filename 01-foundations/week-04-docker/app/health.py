"""
Build a simple health check tool that can be used to check the health of a web service.
"""
def validate_percentage(value, name):

    if value < 0 or value > 100:
        raise ValueError(f"{name} must be between 0 and 100")


def check_resource(value, name):

    validate_percentage(value,name)

    if value >= 90:
        return "CRITICAL"

    if value >= 80:
        return "WARNING"

    return "OK"



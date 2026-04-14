import re

SLOW_THRESHOLD = 60

def analyze_logs(stage_name:str , status:str , duration:float, logs:str):
    result = {
        "stage":stage_name,
        "status":status,
        "failure_reason":None,
        "dependency_issue":False,
        "slow_step": False,
        "suggestion": None
    }

    log_lower = logs.lower()

    if status == "failed":

        if "command not found" in log_lower:
            result['failure_reason'] = "Missing Dependency / package not installed"
            result["suggestion"] = "Run dependency installation before this stage"

        elif "module not found" in log_lower:
            result["failure_reason"] = "Required module missing"
            result['dependency_issue'] = True
            result["suggestion"] = "Install missing module using npm/pip"

        elif "npm err!" in log_lower:
            result["failure_reason"] = "NPM install failed"
            result['dependency_issue'] = True
            result['suggestion'] = "Delete node_modules & package-lock.json and reinstall"
        elif "syntax error" in log_lower:
            result['failure_reason'] = "Code syntax error"
            result['suggestion'] = "Fix syntax error in source code"

        else:
            result['failure_reason'] = "Unknown error"
            result['suggestion'] = "Check full logs for root cause"

    if "peer dep missing" in log_lower or "unable to resolve dependency" in log_lower:
        result['dependency_issue'] = True
        result['suggestion'] = "Fix dependency conflict using --legacy-peer-deps"

    if duration and duration > SLOW_THRESHOLD:
        result['slow_step'] = True
    return result
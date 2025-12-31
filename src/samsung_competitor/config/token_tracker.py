from litellm import success_callback

TOKEN_LOG = []

def log_tokens(kwargs, response, start_time, end_time):
    usage = response.get("usage", {})
    TOKEN_LOG.append({
        "model": kwargs.get("model"),
        "prompt_tokens": usage.get("prompt_tokens", 0),
        "completion_tokens": usage.get("completion_tokens", 0),
        "total_tokens": usage.get("total_tokens", 0),
    })

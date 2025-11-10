def lambda_handler(event, context):
    num = event.get("number")

    if not isinstance(num, int) or num < 2:
        return {"error": "Please provide a positive integer greater than 1."}

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return {"number": num, "is_prime": False}

    return {"number": num, "is_prime": True}

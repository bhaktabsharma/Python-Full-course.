def https_case(status):
    match status:
        case 200:
            return "ok"
        case 404:
            return "not ok"
        case 500:
            return "Internal server error"
        case _:
            return "unknown"
        
print(https_case(404))
print(https_case(500))
print(https_case(100))
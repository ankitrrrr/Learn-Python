def http_status(status):
    match status:
        case 200:
            return "ok"
        case 400:
            return "Not found"
        case 500:
            return "internal server Error"
        case _:
            return "unknown status" # usage print (http_status(200)) 
                             # Output: ok print(http_status(404))
                             # output :Not found print(http_status(500)) 
                             # output: Internal server
print(http_status(400))
print(http_status(500))
print(http_status(233))
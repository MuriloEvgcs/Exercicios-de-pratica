def log_validator():
    count_error, count_warning, count_info = 0,0,0

    while True:
        input_log = input("Type a log and analyze it. ( if you don't want, type exit)").lower()

        if input_log == "exit":
            break
        
        words = input_log.split()

        for word in words:
            if word == "error:":
                count_error+=1
            elif word == "warning:":
                count_warning += 1
            elif word == "info:":
                count_info += 1
        print("Final result\n")
        print(f"Errors: {count_error}\n")
        print(f"warings {count_warning}\n")
        print(f"infos {count_info}")

log_validator()
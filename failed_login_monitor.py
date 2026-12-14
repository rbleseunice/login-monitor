LOG_FILE = "/var/log/auth.log"

def count_failures(log_file=LOG_FILE):
    count = 0
    with open(log_file) as f:
        for line in f:
            if "authentication failure" in line:
                count += 1
    return count

if __name__ == "__main__":
    failures = count_failures()
    print(f"Failed attempts: {failures}")
    if failures >= 3:
        print("ALERT: too many failed logins")
    else:
        print("OK")

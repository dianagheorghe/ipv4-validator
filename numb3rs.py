import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^((?P<interval_1>0|[1-9]\d*))\.((?P<interval_2>0|[1-9]\d*))\.((?P<interval_3>0|[1-9]\d*))\.((?P<interval_4>0|[1-9]\d*))$"
    match = re.match(pattern, ip)
    if match == None:
        return False
    else:
        if int(match.group("interval_1")) > 255 or int(match.group("interval_2")) > 255 or int(match.group("interval_3")) > 255 or int(match.group("interval_4")) > 255:
            return False
        else:
            return True


if __name__ == "__main__":
    main()
class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        check = set("ABCDEFabcdef0123456789")

        if "." in queryIP:
            ip = queryIP.split(".")

            if len(ip) != 4:
                return "Neither"

            for num in ip:
                if not 1 <= len(num) <= 3:
                    return "Neither"

                if not num.isascii() or not num.isdigit():
                    return "Neither"

                if len(num) > 1 and num[0] == "0":
                    return "Neither"

                if int(num) > 255:
                    return "Neither"

            return "IPv4"

        elif ":" in queryIP:
            ip = queryIP.split(":")

            if len(ip) != 8:
                return "Neither"

            for num in ip:
                if not 1 <= len(num) <= 4:
                    return "Neither"

                if not set(num) <= check:
                    return "Neither"

            return "IPv6"

        return "Neither"
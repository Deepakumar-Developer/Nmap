def validIP(ip):
    ip_part = ip.split('.')

    if len(ip_part) != 4:
        return False

    for part in ip_part:
        if part.isdigit():
            if int(part) < 0 or 255 < int(part):
                return False
        else:
            return False

    return True

def validCIDR(subnet):
    if subnet.isdigit() and (1 <= int(subnet) <= 32):
        return True
    return False
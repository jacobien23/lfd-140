from ipaddress import IPv4Address

def is_valid_ipv4(address: str) -> bool:
    try:
        IPv4Address(address)
        return True
    except ValueError:
        return False

def usable_host_count(prefix: int) -> int:
    if prefix < 0 or prefix > 32:
        raise ValueError("prefix must be between 0 and 32")
    if prefix >= 31:
        return 0
    return (2 ** (32 - prefix)) - 2

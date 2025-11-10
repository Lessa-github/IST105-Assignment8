import ipaddress

#
# --- IPv6 EUI-64 Logic ---
#

def mac_to_eui64(mac_address):
    """
    Converts a MAC address to an EUI-64 identifier.
    """
    # 1. Remove common delimiters (:, -, .)
    mac_clean = "".join(mac_address.split(":")).lower()
    if len(mac_clean) != 12:
        raise ValueError("Invalid MAC address format")

    # 2. Split into two halves
    part1 = mac_clean[0:6]
    part2 = mac_clean[6:12]

    # 3. Insert 'fffe' in the middle
    eui_parts = part1 + "fffe" + part2

    # 4. Invert the 7th bit (U/L bit)
    # Convert the first byte (two hex chars) to an integer
    first_byte_int = int(eui_parts[0:2], 16)

    # Use XOR (^) to flip the 7th bit (which is '2' in hex)
    first_byte_int ^= 2

    # Convert back to a 2-digit hex string
    first_byte_hex = format(first_byte_int, '02x')

    # Reassemble the EUI-64
    eui_64 = first_byte_hex + eui_parts[2:]
    return eui_64

def create_ipv6_link_local(mac_address):
    """
    Creates a full link-local IPv6 address (fe80::) from a MAC.
    """
    eui_64 = mac_to_eui64(mac_address)

    # Format as a proper IPv6 address
    eui_int = int(eui_64, 16)

    # fe80:: + EUI-64
    link_local_int = (0xfe80 << 64) | eui_int
    ipv6_addr = ipaddress.IPv6Address(link_local_int)

    return str(ipv6_addr)

def create_ipv6_global(mac_address, prefix="2001:db8::"):
    """
    Creates a global IPv6 address from a MAC and a given prefix.
    Uses the EUI-64 standard.
    """
    eui_64 = mac_to_eui64(mac_address)

    try:
        network = ipaddress.IPv6Network(prefix)
        eui_int = int(eui_64, 16)

        full_ip_int = network.network_address._ip | eui_int
        full_ip = ipaddress.IPv6Address(full_ip_int)

        return str(full_ip)

    except ValueError as e:
        print(f"Error creating global IPv6: {e}")
        return None

#
# --- DHCPv4 Placeholder Logic ---
#

def assign_dhcpv4(mac_address):
    """
    Placeholder logic for DHCPv4.
    """
    try:
        # Simple hash to get a number between 10 and 254
        last_octet = (hash(mac_address) % 245) + 10
        return f"192.168.1.{last_octet}"
    except:
        return "192.168.1.100" # Fallback

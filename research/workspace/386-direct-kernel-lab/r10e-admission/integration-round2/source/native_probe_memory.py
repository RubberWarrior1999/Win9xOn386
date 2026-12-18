"""Read-only 80386 page-table walking for bounded private-probe data, never MMU writes."""
import struct

class ProbeReadUnavailable(Exception):
    pass

def read_linear_ram(read_phys, cr3, address, length, ram_bytes=32*1024*1024):
    if not 0 < length <= 65536:
        raise ProbeReadUnavailable('Read exceeds private-probe bound')
    directory = cr3 & 0xfffff000
    if directory + 4096 > ram_bytes:
        raise ProbeReadUnavailable('Directory outside RAM')
    result = bytearray()
    mappings = []

    def word(at):
        if not 0 <= at <= ram_bytes-4:
            raise ProbeReadUnavailable('Page-table read outside RAM')
        data = read_phys(at, 4)
        if len(data) != 4:
            raise ProbeReadUnavailable('Short page-table read')
        return struct.unpack('<I', data)[0]

    while len(result) < length:
        linear = (address + len(result)) & 0xffffffff
        pde_at = directory + (linear >> 22)*4
        pde = word(pde_at)
        if not pde & 1:
            raise ProbeReadUnavailable('Nonpresent PDE')
        if pde & 0x80:
            raise ProbeReadUnavailable('PSE is outside this 386/Cx486 contract')
        pte_at = (pde & 0xfffff000) + ((linear >> 12) & 1023)*4
        pte = word(pte_at)
        if not pte & 1:
            raise ProbeReadUnavailable('Nonpresent PTE')
        physical = (pte & 0xfffff000) | (linear & 4095)
        count = min(length-len(result), 4096-(linear & 4095))
        if physical + count > ram_bytes:
            raise ProbeReadUnavailable('Probe bytes outside RAM')
        data = read_phys(physical, count)
        if len(data) != count:
            raise ProbeReadUnavailable('Short probe read')
        mappings.append({'linear': linear, 'physical': physical, 'bytes': count,
                         'PDE_address': pde_at, 'PDE': pde, 'PTE_address': pte_at, 'PTE': pte})
        result.extend(data)
    return bytes(result), mappings

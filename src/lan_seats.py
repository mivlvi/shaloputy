import ipaddress
import re
import socket
from dataclasses import dataclass

@dataclass(frozen=True)
class Doorway:
    address: str
    caption: str
    peers: object = None

    def accepts(self, visitor, destination):
        return bool(self.peers and destination == self.address and visitor in self.peers)

def _adapter(label, address, mask):
    ip = ipaddress.IPv4Address(address)
    if ip.is_loopback or ip.is_link_local or ip.is_unspecified or ip.is_multicast:
        return
    alias = label.casefold()
    vpn = ''
    width = mask
    if 'hamachi' in alias or re.fullmatch(r'ham\d+', alias):
        vpn = 'Hamachi'
        if address.startswith('25.'):
            width = 8
    elif 'radmin' in alias:
        vpn = 'Radmin VPN'
        if address.startswith('26.'):
            width = 8
    elif 'zerotier' in alias or re.fullmatch(r'zt[a-z0-9]{6,}', alias):
        vpn = 'ZeroTier'
    if vpn and width and width != '0.0.0.0':
        group = ipaddress.IPv4Network((address, width), strict=False)
        if group.prefixlen >= 8:
            return Doorway(address, vpn, group)
    if ip.is_private:
        return Doorway(address, vpn or label)

def invitations(preferred):
    import psutil
    live = psutil.net_if_stats()
    doors = {}
    for label, entries in psutil.net_if_addrs().items():
        if label in live and not live[label].isup:
            continue
        for item in entries:
            if item.family != socket.AF_INET:
                continue
            door = _adapter(label, item.address, item.netmask)
            if door:
                doors[item.address] = door
    def _order(door):
        virtual = door.caption.lower().startswith(('vethernet','docker','br-','virbr','vmware','virtualbox'))
        return (door.address != preferred, virtual, bool(door.peers), not door.address.startswith('192.168.'), door.address)
    return sorted(doors.values(), key=_order) or [Doorway('127.0.0.1','Только этот компьютер')]

"""Vendor feed defaults.

`venue_mic` is feed metadata: rows that omit it trade on the vendor's primary
venue. `currency` is the vendor's *reporting* currency, used for reference
data only. Trade economics must come from the row itself.
"""

VENDOR_DEFAULTS = {
    "apex": {"venue_mic": "XNAS", "currency": "USD"},
    "meridian": {"venue_mic": "XLON", "currency": "GBP"},
    "corsica": {"venue_mic": "XPAR", "currency": "EUR"},
}

KNOWN_FEEDS = tuple(VENDOR_DEFAULTS)

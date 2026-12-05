from vision import decide

assert decide("OTHER", 0.95, 300)[0] == "REJECT"
assert decide("PLASTIC", 0.50, 300)[0] == "REJECT"
assert decide("ORGANIC", 0.90, 300)[0] == "WET"
assert decide("METAL", 0.90, 900)[0] == "METAL"
assert decide("PAPER", 0.90, 900, probe_reliable=True)[0] == "REJECT"
assert decide("PAPER", 0.90, 900, probe_reliable=False)[0] == "PAPER"
print("All rule tests passed")
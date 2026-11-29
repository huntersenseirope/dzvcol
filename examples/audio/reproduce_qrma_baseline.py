# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from qseb.audio import build_qrma_circuit

audio = [[1, -2, 3, 0], [-1, 2, -3, 1]]
circuit, spec = build_qrma_circuit(audio)
print(spec)
print(circuit.draw(output="text"))

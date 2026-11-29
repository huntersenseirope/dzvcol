# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import json

from qseb.audio.multichannel import create_stereo_example
from qseb.audio.qrma_benchmark import compare_qrma_frqa

print(json.dumps(compare_qrma_frqa(create_stereo_example().samples, 3), indent=2))

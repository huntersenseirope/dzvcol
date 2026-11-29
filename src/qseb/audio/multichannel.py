# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Deterministic multichannel examples for the QRMA baseline."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MultichannelAudio:
    samples: list[list[int]]

    @property
    def channels(self) -> int:
        return len(self.samples)

    @property
    def samples_per_channel(self) -> int:
        return len(self.samples[0]) if self.samples else 0


def create_stereo_example() -> MultichannelAudio:
    return MultichannelAudio(samples=[[1, -2, 3, 0], [-1, 2, -3, 1]])

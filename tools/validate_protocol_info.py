#!/usr/bin/env python3
"""Validate protocol metadata against the Mojang 1.26.70 protocol release."""

import json
from pathlib import Path

EXPECTED_PACKETS = {
    "ClientboundMatchmakingStatePacket": 353,
    "ServerboundStonecutterSetRecipePacket": 354,
    "ClientboundStonecutterSetRecipePacket": 355,
    "ServerboundMatchmakingCancelPacket": 356,
    "SetPassengerOfBlockPacket": 357,
    "ServerboundCursorItemDragPacket": 358,
    "ClientboundPlayAudioContentPacket": 359,
    "ServerboundRegisterAudioContentPacket": 360,
    "ChatPacket": 361,
    "ServerboundRequestOnlineMusicPlaybackPacket": 362,
    "ClientboundOnlineMusicPlaybackResponsePacket": 363,
    "PlayerToggleArmorVisibilityRequestPacket": 364,
    "ClientboundMusicPlaybackFailurePacket": 365,
    "VirtualContainerOpenPacket": 366,
    "VirtualContainerClosePacket": 367,
}

def main() -> None:
    data = json.loads(Path("protocol_info.json").read_text(encoding="utf-8"))
    version = data["version"]
    assert (version["major"], version["minor"], version["patch"]) == (1, 26, 70)
    assert version["protocol_version"] == 2259

    packets = data["packets"]
    for name, packet_id in EXPECTED_PACKETS.items():
        assert packets.get(name) == packet_id, f"{name}: expected {packet_id}, got {packets.get(name)}"

    assert "AddVolumeEntityPacket" not in packets
    assert "RemoveVolumeEntityPacket" not in packets
    ids = list(packets.values())
    assert len(ids) == len(set(ids)), "Duplicate packet IDs found"
    print(f"Validated protocol {version['protocol_version']} with {len(packets)} packet IDs")

if __name__ == "__main__":
    main()

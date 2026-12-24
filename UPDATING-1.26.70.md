# Bedrock 1.26.70 data migration

This branch tracks the data migration for Minecraft Bedrock 1.26.70 / protocol 2259.
The package identity and licensing remain those of the official PMMP BedrockData project.

## Implemented in this branch

- Updated protocol_info.json version metadata to 1.26.70 / protocol 2259.
- Updated the packet ID map with the seven protocol 2259 packet IDs.
- Removed AddVolumeEntityPacket (166) and RemoveVolumeEntityPacket (167) from the map.

## Source and metadata limitations

The upstream `pmmp/BedrockData` repository is archived and currently exposes
its latest version branch as `bedrock-1.26.20`. It does not provide an official
1.26.70 generated dataset to merge. The 1.26.70 protocol schemas from Mojang
describe packet wire formats, not block/item/biome/recipe datasets.

The `version.revision` value currently set to `0` in `protocol_info.json`
is provisional: the Mojang protocol metadata confirms protocol 2259 and game
version 1.26.70, but does not define this BedrockData-specific revision field.
It must be checked against a reproducible 1.26.70 data extraction before release.

## Still required

The protocol metadata is not a replacement for the versioned game data. The following
must be regenerated or verified from an authorized 1.26.70 vanilla server/client data extraction and validated captures:

- canonical block states, block maps and block properties;
- item network dictionary, item tags and item mappings;
- entity identifiers and entity ID maps;
- biome definitions and biome ID mappings;
- creative inventory contents, recipes and relevant enum JSON;
- sound/event mappings and command argument metadata.

Do not copy data from unrelated forks or infer changed IDs. Keep provenance for every
generated data file and validate consumers/code generation before declaring completion.


## Current extraction blocker

The official Bedrock Dedicated Server 1.26.70.3 archive downloads and passes SHA-256 verification, but PMMP's current mapping mod/devkit cannot load against this binary: `libmapping.so` requires the missing `BinaryStream::writeUnsignedVarInt(unsigned int, char const*, char const*)` symbol, and `libCoreMod.so` requires the missing `BedrockLog::_areaFilterString` symbol. Therefore the automated run does not generate the block/item/biome/recipe datasets yet. No placeholder datasets are committed.

Temporary validation of 1.26.70 mapping compatibility patches.

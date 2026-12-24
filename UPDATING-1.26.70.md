# Bedrock 1.26.70 data migration

This branch tracks the data migration for Minecraft Bedrock 1.26.70 / protocol 2259.
The package identity and licensing remain those of the official PMMP BedrockData project.

## Implemented in this branch

- Updated protocol_info.json version metadata to 1.26.70 / protocol 2259.
- Updated the packet ID map with the seven protocol 2259 packet IDs.
- Removed AddVolumeEntityPacket (166) and RemoveVolumeEntityPacket (167) from the map.

## Still required

The protocol metadata is not a replacement for the versioned game data. The following
must be regenerated or verified from authoritative 1.26.70 sources and vanilla captures:

- canonical block states, block maps and block properties;
- item network dictionary, item tags and item mappings;
- entity identifiers and entity ID maps;
- biome definitions and biome ID mappings;
- creative inventory contents, recipes and relevant enum JSON;
- sound/event mappings and command argument metadata.

Do not copy data from unrelated forks or infer changed IDs. Keep provenance for every
generated data file and validate consumers/code generation before declaring completion.

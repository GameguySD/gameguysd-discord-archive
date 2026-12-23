import json
import os
import shutil

# BattleBlock channel list
with open("bbt_channels.json", "r", encoding="utf-8") as f:
    bbt_channels = json.load(f)

source = "messages"
output = "bbt_archive"

# Create output folders
os.makedirs(os.path.join(output, "messages"), exist_ok=True)

exported = 0

for channel_id, channel_name in bbt_channels.items():
    src_folder = os.path.join(source, "c" + channel_id)

    if not os.path.exists(src_folder):
        print(f"Missing: {channel_id}")
        continue

    dst_folder = os.path.join(output, "messages", "c" + channel_id)

    shutil.copytree(
        src_folder,
        dst_folder,
        dirs_exist_ok=True
    )

    exported += 1
    print(f"Copied #{channel_name} ({channel_id})")

# Copy channel index
with open(
    os.path.join(output, "channels.json"),
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        bbt_channels,
        f,
        indent=2,
        ensure_ascii=False
    )

print()
print(f"Exported {exported} BattleBlock channels")
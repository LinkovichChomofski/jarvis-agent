#!/bin/sh
set -eu

source_dir="$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)"
state_dir="${JARVIS_STATE_DIR:-$HOME/Library/Application Support/Jarvis}"
app="$state_dir/JarvisReminders.app"
umask 077
mkdir -p "$app/Contents/MacOS"
cat > "$app/Contents/Info.plist" <<'PLIST'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "https://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleIdentifier</key><string>org.jarvisstarter.reminders</string>
    <key>CFBundleExecutable</key><string>JarvisReminders</string>
    <key>CFBundleName</key><string>Jarvis Reminders</string>
    <key>CFBundlePackageType</key><string>APPL</string>
    <key>CFBundleVersion</key><string>1</string>
    <key>NSRemindersFullAccessUsageDescription</key>
    <string>Jarvis reads only the selected Exchange task lists for your private weekly preview.</string>
</dict>
</plist>
PLIST

# Keep compiler cache in a writable directory and attach the usage description to the executable.
mkdir -p "$state_dir/module-cache"
MACOSX_DEPLOYMENT_TARGET=14.0 /usr/bin/swiftc -parse-as-library \
    -module-cache-path "$state_dir/module-cache" \
    -Xlinker -sectcreate -Xlinker __TEXT -Xlinker __info_plist -Xlinker "$app/Contents/Info.plist" \
    "$source_dir/RemindersReader.swift" -o "$app/Contents/MacOS/JarvisReminders"
/usr/bin/codesign --force --sign - "$app" >&2
printf '%s\n' "$app/Contents/MacOS/JarvisReminders"

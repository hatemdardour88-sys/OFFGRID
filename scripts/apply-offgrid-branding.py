#!/usr/bin/env python3
"""Apply OFFGRID-owned visual identity overlays to the pinned upstream apps."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(path: str) -> str:
    file = ROOT / path
    if not file.is_file():
        raise FileNotFoundError(f"Required upstream file is missing: {path}")
    return file.read_text(encoding="utf-8")

def write(path: str, content: str) -> None:
    (ROOT / path).write_text(content, encoding="utf-8")

def replace_section(source: str, start_marker: str, end_marker: str,
                    replacement: str, already_marker: str, label: str) -> str:
    if already_marker in source:
        print(f"Already applied: {label}")
        return source
    start = source.find(start_marker)
    if start < 0:
        raise RuntimeError(f"Could not locate start marker for {label}")
    end = source.find(end_marker, start)
    if end < 0:
        raise RuntimeError(f"Could not locate end marker for {label}")
    return source[:start] + replacement + source[end:]

def patch_ios() -> None:
    path = "upstream/ios/bitchat/Utils/Theme.swift"
    source = read(path)
    replacement = """    static func matrix(_ colorScheme: ColorScheme) -> ThemePalette {
        let isDark = colorScheme == .dark
        let forest = Color(red: 0.078, green: 0.141, blue: 0.114)
        let deepForest = Color(red: 0.055, green: 0.090, blue: 0.071)
        let warmStone = Color(red: 0.918, green: 0.902, blue: 0.855)
        let sage = Color(red: 0.851, green: 0.898, blue: 0.847)
        let olive = Color(red: 0.659, green: 0.706, blue: 0.608)
        return ThemePalette(
            background: isDark ? deepForest : warmStone,
            primary: isDark ? warmStone : forest,
            secondary: isDark ? sage : Color(red: 0.29, green: 0.36, blue: 0.30),
            accent: isDark ? sage : forest,
            accentForeground: isDark ? deepForest : .white,
            locationAccent: isDark ? olive : Color(red: 0.31, green: 0.40, blue: 0.31),
            accentBlue: isDark ? sage : forest,
            alertRed: Color(red: 0.75, green: 0.25, blue: 0.22),
            divider: isDark ? Color.white.opacity(0.13) : forest.opacity(0.12),
            cardBackground: isDark ? sage.opacity(0.075) : forest.opacity(0.055),
            cardBorder: isDark ? sage.opacity(0.20) : forest.opacity(0.14),
            cardRadius: 8,
            buttonRadius: 6
        )
    }

    static func liquidGlass(_ colorScheme: ColorScheme) -> ThemePalette {
        let isDark = colorScheme == .dark
        let forest = Color(red: 0.078, green: 0.141, blue: 0.114)
        let deepForest = Color(red: 0.055, green: 0.090, blue: 0.071)
        let warmStone = Color(red: 0.918, green: 0.902, blue: 0.855)
        let sage = Color(red: 0.851, green: 0.898, blue: 0.847)
        let olive = Color(red: 0.659, green: 0.706, blue: 0.608)
        return ThemePalette(
            background: isDark ? deepForest : warmStone,
            primary: isDark ? warmStone : forest,
            secondary: isDark ? sage : Color(red: 0.29, green: 0.36, blue: 0.30),
            accent: isDark ? sage : forest,
            accentForeground: isDark ? deepForest : .white,
            locationAccent: isDark ? olive : Color(red: 0.31, green: 0.40, blue: 0.31),
            accentBlue: isDark ? sage : forest,
            alertRed: Color(red: 0.75, green: 0.25, blue: 0.22),
            divider: isDark ? Color.white.opacity(0.12) : forest.opacity(0.11),
            cardBackground: isDark ? Color.white.opacity(0.055) : Color.white.opacity(0.55),
            cardBorder: isDark ? sage.opacity(0.15) : forest.opacity(0.10),
            cardRadius: 14,
            buttonRadius: 12
        )
    }
"""
    source = replace_section(
        source,
        "    static func matrix(_ colorScheme: ColorScheme) -> ThemePalette {",
        "\n}\n\nprivate struct AppThemeKey",
        replacement,
        "let deepForest = Color(red: 0.055, green: 0.090, blue: 0.071)",
        "iOS OFFGRID theme palette",
    )
    old_gradient = """? [Color(red: 0.055, green: 0.058, blue: 0.068), Color(red: 0.025, green: 0.025, blue: 0.032)]
                    : [Color(red: 0.965, green: 0.968, blue: 0.976), Color(red: 0.945, green: 0.950, blue: 0.962)]"""
    new_gradient = """? [Color(red: 0.078, green: 0.141, blue: 0.114), Color(red: 0.035, green: 0.067, blue: 0.051)]
                    : [Color(red: 0.945, green: 0.933, blue: 0.890), Color(red: 0.890, green: 0.878, blue: 0.831)]"""
    if old_gradient in source:
        source = source.replace(old_gradient, new_gradient, 1)
    elif "Color(red: 0.035, green: 0.067, blue: 0.051)" not in source:
        raise RuntimeError("Could not locate iOS root background gradient")
    write(path, source)

    project_path = "upstream/ios/bitchat.xcodeproj/project.pbxproj"
    project = read(project_path)
    before = "INFOPLIST_KEY_CFBundleDisplayName = bitchat;"
    after = "INFOPLIST_KEY_CFBundleDisplayName = OFFGRID;"
    if before in project:
        project = project.replace(before, after)
    elif after not in project:
        raise RuntimeError("Could not locate iOS app display-name build settings")
    write(project_path, project)


def patch_ios_brand_mark() -> None:
    path = "upstream/ios/bitchat/Views/Components/UnifiedChrome.swift"
    source = read(path)
    mark = """/// OFFGRID's compact identity mark: four open corners around a central node.
private struct OFFGRIDMark: View {
    @ThemedPalette private var palette
    let size: CGFloat

    var body: some View {
        ZStack {
            Path { path in
                let near = size * 0.19
                let far = size * 0.39
                let oppositeNear = size * 0.61
                let oppositeFar = size * 0.81
                path.move(to: CGPoint(x: near, y: far))
                path.addLine(to: CGPoint(x: near, y: near))
                path.addLine(to: CGPoint(x: far, y: near))
                path.move(to: CGPoint(x: oppositeNear, y: near))
                path.addLine(to: CGPoint(x: oppositeFar, y: near))
                path.addLine(to: CGPoint(x: oppositeFar, y: far))
                path.move(to: CGPoint(x: oppositeFar, y: oppositeNear))
                path.addLine(to: CGPoint(x: oppositeFar, y: oppositeFar))
                path.addLine(to: CGPoint(x: oppositeNear, y: oppositeFar))
                path.move(to: CGPoint(x: far, y: oppositeFar))
                path.addLine(to: CGPoint(x: near, y: oppositeFar))
                path.addLine(to: CGPoint(x: near, y: oppositeNear))
            }
            .stroke(
                palette.accent,
                style: StrokeStyle(
                    lineWidth: max(1, size * 0.075),
                    lineCap: .round,
                    lineJoin: .round
                )
            )

            Circle()
                .fill(palette.accent)
                .frame(width: size * 0.19, height: size * 0.19)
        }
        .frame(width: size, height: size)
        .accessibilityHidden(true)
    }
}

"""
    anchor = "/// Descriptor for one destination in the top-left section dropdown menu."
    if "private struct OFFGRIDMark: View" not in source:
        if anchor not in source:
            raise RuntimeError("Could not locate iOS navigation insertion point")
        source = source.replace(anchor, mark + anchor, 1)

    old_wide = """    private var wideNavStrip: some View {
        HStack(spacing: 4) {
            ForEach(items) { item in"""
    new_wide = """    private var wideNavStrip: some View {
        HStack(spacing: 4) {
            OFFGRIDMark(size: 16)
                .padding(.horizontal, 3)

            ForEach(items) { item in"""
    if old_wide in source:
        source = source.replace(old_wide, new_wide, 1)
    elif "OFFGRIDMark(size: 16)" not in source:
        raise RuntimeError("Could not locate iOS wide navigation strip")

    old_compact = """        } label: {
            HStack(spacing: 6) {
                Text(currentTitle)"""
    new_compact = """        } label: {
            HStack(spacing: 6) {
                OFFGRIDMark(size: 18)
                Text(currentTitle)"""
    if old_compact in source:
        source = source.replace(old_compact, new_compact, 1)
    elif "OFFGRIDMark(size: 18)" not in source:
        raise RuntimeError("Could not locate iOS compact navigation title")
    write(path, source)


def patch_android_brand_mark() -> None:
    path = "upstream/android/app/src/main/java/com/bitchat/android/core/ui/component/button/BitChatBrandButton.kt"
    source = read(path)
    newline = chr(10)
    source = source.replace(
        "import androidx.compose.ui.graphics.Color" + newline,
        "import androidx.compose.ui.graphics.Color" + newline
        + "import androidx.compose.ui.res.painterResource" + newline
    )
    source = source.replace(
        "import com.bitchat.android.core.ui.icon.BitChatIcon" + newline,
        "import com.bitchat.android.R" + newline
    )
    old = """            imageVector = BitChatIcon,
            contentDescription = contentDescription,"""
    new = """            painter = painterResource(R.drawable.ic_offgrid_mark),
            contentDescription = contentDescription,"""
    if old in source:
        source = source.replace(old, new, 1)
    elif "painter = painterResource(R.drawable.ic_offgrid_mark)" not in source:
        raise RuntimeError("Could not locate Android brand icon renderer")
    write(path, source)

    drawable_path = "upstream/android/app/src/main/res/drawable/ic_offgrid_mark.xml"
    drawable = """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#00000000"
        android:strokeColor="#FFFFFFFF"
        android:strokeWidth="1.8"
        android:strokeLineCap="round"
        android:strokeLineJoin="round"
        android:pathData="M8,3.8H6.5C5,3.8 3.8,5 3.8,6.5V8 M16,3.8H17.5C19,3.8 20.2,5 20.2,6.5V8 M20.2,16V17.5C20.2,19 19,20.2 17.5,20.2H16 M8,20.2H6.5C5,20.2 3.8,19 3.8,17.5V16" />
    <path
        android:fillColor="#FFFFFFFF"
        android:pathData="M12,8.8A3.2,3.2 0,1 0,12 15.2A3.2,3.2 0,1 0,12 8.8" />
</vector>
"""
    write(drawable_path, drawable)


def patch_android() -> None:
    path = "upstream/android/app/src/main/java/com/bitchat/android/ui/theme/Theme.kt"
    source = read(path)
    dark = """internal val DarkBitchatColorScheme = darkColorScheme(
    primary = Color(0xFFD9E5D8),
    onPrimary = Color(0xFF14241D),
    primaryContainer = Color(0xFF2C4034),
    onPrimaryContainer = Color(0xFFEAE6DA),
    secondary = Color(0xFFA8B49B),
    onSecondary = Color(0xFF14241D),
    secondaryContainer = Color(0xFF35483A),
    onSecondaryContainer = Color(0xFFEAE6DA),
    tertiary = DarkBitchatPalette.accentOrange,
    onTertiary = Color(0xFF14241D),
    background = Color(0xFF101A15),
    onBackground = Color(0xFFEAE6DA),
    surface = Color(0xFF14241D),
    onSurface = Color(0xFFEAE6DA),
    surfaceVariant = Color(0xFF24352B),
    onSurfaceVariant = Color(0xFFB7C4B5),
    outline = Color(0xFF526257),
    outlineVariant = Color(0xFF35463A),
    error = Color(0xFFE07D72),
    onError = Color(0xFF24110F)"""
    source = replace_section(
        source, "internal val DarkBitchatColorScheme = darkColorScheme(",
        "\n)\n\ninternal val LightBitchatColorScheme",
        dark, "primary = Color(0xFFD9E5D8)", "Android dark OFFGRID palette",
    )
    light = """internal val LightBitchatColorScheme = lightColorScheme(
    primary = Color(0xFF385944),
    onPrimary = Color.White,
    primaryContainer = Color(0xFFD9E5D8),
    onPrimaryContainer = Color(0xFF14241D),
    secondary = Color(0xFF66765F),
    onSecondary = Color.White,
    secondaryContainer = Color(0xFFE1E7DA),
    onSecondaryContainer = Color(0xFF26392D),
    tertiary = LightBitchatPalette.accentOrange,
    onTertiary = Color.White,
    background = Color(0xFFEAE6DA),
    onBackground = Color(0xFF14241D),
    surface = Color(0xFFF2F0E7),
    onSurface = Color(0xFF14241D),
    surfaceVariant = Color(0xFFE1E7DA),
    onSurfaceVariant = Color(0xFF48574B),
    outline = Color(0xFFB7C3B4),
    outlineVariant = Color(0xFFCAD3C7),
    error = Color(0xFFB3261E),
    onError = Color.White"""
    source = replace_section(
        source, "internal val LightBitchatColorScheme = lightColorScheme(",
        "\n)\n\n@Composable",
        light, "primary = Color(0xFF385944)", "Android light OFFGRID palette",
    )
    write(path, source)

    palette_path = "upstream/android/app/src/main/java/com/bitchat/android/ui/theme/BitchatPalette.kt"
    palette = read(palette_path)
    dark_palette = """val DarkBitchatPalette = BitchatPalette(
    inputOutline = Color(0xFF526257),
    inputOutlineFocused = Color(0xFFA8B49B),
    inputSurface = Color(0xFF101A15),
    inputSurfaceFocused = Color(0xFF1D2D23),
    inputButton = Color(0xFF2A3C30),
    textTertiary = Color(0xFFA8B49B),
    accentOrange = Color(0xFFA8B49B),
    accentPurple = Color(0xFFD9E5D8),
    peerColors = PeerColorStyle.Dark,"""
    palette = replace_section(
        palette, "val DarkBitchatPalette = BitchatPalette(",
        "\n)\n\nval LightBitchatPalette",
        dark_palette, "accentPurple = Color(0xFFD9E5D8)", "Android dark OFFGRID component palette",
    )
    light_palette = """val LightBitchatPalette = BitchatPalette(
    inputOutline = Color(0xFFCAD3C7),
    inputOutlineFocused = Color(0xFF66765F),
    inputSurface = Color(0xFFEAE6DA),
    inputSurfaceFocused = Color(0xFFE1E7DA),
    inputButton = Color(0xFFD9E5D8),
    textTertiary = Color(0xFF66765F),
    accentOrange = Color(0xFF66765F),
    accentPurple = Color(0xFF385944),
    peerColors = PeerColorStyle.Light,"""
    palette = replace_section(
        palette, "val LightBitchatPalette = BitchatPalette(",
        "\n)\n\nval LocalBitchatPalette",
        light_palette, "accentPurple = Color(0xFF385944)", "Android light OFFGRID component palette",
    )
    write(palette_path, palette)

    strings_path = "upstream/android/app/src/main/res/values/strings.xml"
    strings = read(strings_path)
    def brand_string(match: re.Match[str]) -> str:
        body = match.group(2)
        body = re.sub(r"(?i)bitchatters", "OFFGRID peers", body)
        body = re.sub(r"(?i)bitchat", "OFFGRID", body)
        return match.group(1) + body + match.group(3)
    strings, count = re.subn(
        r"(<string\b[^>]*>)(.*?)(</string>)",
        brand_string,
        strings,
        flags=re.DOTALL,
    )
    if count == 0:
        raise RuntimeError("Could not find Android string resources")
    write(strings_path, strings)


def _png_chunk(kind: bytes, data: bytes) -> bytes:
    import struct
    import zlib
    payload = kind + data
    return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload) & 0xFFFFFFFF)


def _offgrid_icon_png(size: int) -> bytes:
    """Create the OFFGRID forest/sage app icon as RGBA PNG using only stdlib."""
    import struct
    import zlib

    if size < 16 or size > 2048:
        raise ValueError(f"Unsupported OFFGRID icon size: {size}")

    forest = (20, 36, 29, 255)   # #14241D
    sage = (217, 229, 216, 255)  # #D9E5D8
    segments = (
        ((0.19, 0.39), (0.19, 0.19)),
        ((0.19, 0.19), (0.39, 0.19)),
        ((0.61, 0.19), (0.81, 0.19)),
        ((0.81, 0.19), (0.81, 0.39)),
        ((0.81, 0.61), (0.81, 0.81)),
        ((0.81, 0.81), (0.61, 0.81)),
        ((0.39, 0.81), (0.19, 0.81)),
        ((0.19, 0.81), (0.19, 0.61)),
    )
    stroke_radius_sq = (0.0375) ** 2
    center_radius_sq = (0.095) ** 2
    raw = bytearray()

    for y in range(size):
        raw.append(0)  # PNG filter: None
        py = (y + 0.5) / size
        for x in range(size):
            px = (x + 0.5) / size
            mark = (px - 0.5) ** 2 + (py - 0.5) ** 2 <= center_radius_sq
            if not mark:
                for (ax, ay), (bx, by) in segments:
                    dx = bx - ax
                    dy = by - ay
                    denom = dx * dx + dy * dy
                    t = ((px - ax) * dx + (py - ay) * dy) / denom
                    t = min(1.0, max(0.0, t))
                    qx = ax + t * dx
                    qy = ay + t * dy
                    if (px - qx) ** 2 + (py - qy) ** 2 <= stroke_radius_sq:
                        mark = True
                        break
            raw.extend(sage if mark else forest)

    header = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", header)
        + _png_chunk(b"IDAT", zlib.compress(bytes(raw), 9))
        + _png_chunk(b"IEND", b"")
    )


def patch_ios_launcher_icon() -> None:
    asset_dir = ROOT / "upstream/ios/bitchat/Assets.xcassets/AppIcon.appiconset"
    if not asset_dir.is_dir():
        raise FileNotFoundError(f"iOS AppIcon asset catalog is missing: {asset_dir}")
    icons = {
        "icon_16x16.png": 16,
        "icon_16x16@2x.png": 32,
        "icon_32x32.png": 32,
        "icon_32x32@2x.png": 64,
        "icon_128x128.png": 128,
        "icon_128x128@2x.png": 256,
        "icon_256x256.png": 256,
        "icon_256x256@2x.png": 512,
        "icon_512x512.png": 512,
        "icon_512x512@2x.png": 1024,
        "icon_1024x1024.png": 1024,
    }
    for filename, size in icons.items():
        (asset_dir / filename).write_bytes(_offgrid_icon_png(size))


def patch_android_launcher_icon() -> None:
    resources = ROOT / "upstream/android/app/src/main/res"
    adaptive_files = {
        "drawable/ic_launcher_background.xml": """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:fillColor="#FF14241D" android:pathData="M0,0h108v108H0z" />
</vector>
""",
        "drawable/ic_launcher_foreground.xml": """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#00000000"
        android:strokeColor="#FFD9E5D8"
        android:strokeWidth="8.1"
        android:strokeLineCap="round"
        android:strokeLineJoin="round"
        android:pathData="M20.5,42.1V20.5H42.1 M65.9,20.5H87.5V42.1 M87.5,65.9V87.5H65.9 M42.1,87.5H20.5V65.9" />
    <path
        android:fillColor="#FFD9E5D8"
        android:pathData="M54,43.7A10.3,10.3 0,1 0,54 64.3A10.3,10.3 0,1 0,54 43.7" />
</vector>
""",
        "drawable/ic_launcher_monochrome.xml": """<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#00000000"
        android:strokeColor="#FFFFFFFF"
        android:strokeWidth="8.1"
        android:strokeLineCap="round"
        android:strokeLineJoin="round"
        android:pathData="M20.5,42.1V20.5H42.1 M65.9,20.5H87.5V42.1 M87.5,65.9V87.5H65.9 M42.1,87.5H20.5V65.9" />
    <path
        android:fillColor="#FFFFFFFF"
        android:pathData="M54,43.7A10.3,10.3 0,1 0,54 64.3A10.3,10.3 0,1 0,54 43.7" />
</vector>
""",
    }
    for relative, content in adaptive_files.items():
        target = resources / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    density_sizes = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    for folder, size in density_sizes.items():
        directory = resources / folder
        directory.mkdir(parents=True, exist_ok=True)
        icon = _offgrid_icon_png(size)
        (directory / "ic_launcher.png").write_bytes(icon)
        (directory / "ic_launcher_round.png").write_bytes(icon)


def main() -> None:
    patch_ios()
    patch_android()
    patch_ios_brand_mark()
    patch_android_brand_mark()
    patch_ios_launcher_icon()
    patch_android_launcher_icon()
    print("OFFGRID identity overlay applied to iOS and Android source trees.")

if __name__ == "__main__":
    main()

[app]
title = PixLab
package.name = pixlab
package.domain = org.ghadab
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.1,pillow
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a
android.accept_sdk_license = True
android.api = 34
android.minapi = 21
android.build_tools_version = 34.0.0

[buildozer]
log_level = 2
warn_on_root = 1

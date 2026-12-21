[app]
title = GhostsClone
package.name = ghostsclone
package.domain = org.ghosts
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,so
version = 1.9.9

source.include_patterns = bin/*

requirements = python3,kivy,pyjnius,android,libffi==3.4.4

android.permissions = INTERNET, ACCESS_NETWORK_STATE, BIND_VPN_SERVICE, FOREGROUND_SERVICE
android.minapi = 24
android.ndk_api = 24
android.archs = arm64-v8a
android.allow_backup = True
android.copy_libs = 1
android.ndk = 28c
p4a.branch = v2024.01.21
android.api = 36
android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 0

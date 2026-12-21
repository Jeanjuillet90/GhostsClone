[app]
title = GhostsClone
package.name = ghostsclone
package.domain = org.ghosts
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,so
version = 1.9.9

source.include_patterns = bin/*

requirements = python3,kivy,pyjnius,android

android.permissions = INTERNET, ACCESS_NETWORK_STATE, BIND_VPN_SERVICE, FOREGROUND_SERVICE
android.api = 33
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a
android.allow_backup = True
android.copy_libs = 1 android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True android.build_tools_version = 35.0.0
android.skip_update = True
android.accept_sdk_license = True android.skip_update = True


[buildozer]
log_level = 2
warn_on_root = 0


#!/usr/bin/env python3
"""Allow device builds without provisioning profiles (unsigned/ad-hoc IPA)."""
import sys

PATCHES = [
    (
        'build-system/bazel-rules/rules_apple/apple/internal/partials/provisioning_profile.bzl',
        '''    if not profile_artifact:
        fail(
            "\\n".join([
                "ERROR: In {}:".format(str(rule_label)),
                "Building for device, but no provisioning_profile attribute was set.",
            ]),
        )''',
        '''    if not profile_artifact:
        return struct(bundle_files = [])''',
    ),
    (
        'build-system/bazel-rules/rules_apple/apple/internal/codesigning_support.bzl',
        '''    if (platform_prerequisites.platform.is_device and
        rule_descriptor.requires_signing_for_device and
        not provisioning_profile):''',
        '''    if False:
        # patched: unsigned device builds are allowed''',
    ),
]


def main():
    failed = False
    for path, old, new in PATCHES:
        try:
            with open(path) as f:
                src = f.read()
        except FileNotFoundError:
            print('missing', path, file=sys.stderr)
            failed = True
            continue
        if new in src:
            print('already patched:', path)
            continue
        if old not in src:
            print('unexpected layout:', path, file=sys.stderr)
            failed = True
            continue
        with open(path, 'w') as f:
            f.write(src.replace(old, new, 1))
        print('patched:', path)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())

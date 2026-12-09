#!/usr/bin/env python3
"""Allow device builds without provisioning profiles (unsigned/ad-hoc IPA)."""
import sys

PATH = 'build-system/bazel-rules/rules_apple/apple/internal/partials/provisioning_profile.bzl'

OLD = '''    if not profile_artifact:
        fail(
            "\\n".join([
                "ERROR: In {}:".format(str(rule_label)),
                "Building for device, but no provisioning_profile attribute was set.",
            ]),
        )'''

NEW = '''    if not profile_artifact:
        return struct(bundle_files = [])'''


def main():
    with open(PATH) as f:
        src = f.read()
    if NEW in src:
        print('already patched')
        return 0
    if OLD not in src:
        print('unexpected provisioning_profile.bzl layout', file=sys.stderr)
        return 1
    with open(PATH, 'w') as f:
        f.write(src.replace(OLD, NEW, 1))
    print('patched rules_apple: provisioning profiles are optional')
    return 0


if __name__ == '__main__':
    sys.exit(main())

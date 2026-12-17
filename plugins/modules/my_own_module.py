#!/usr/bin/python
# Copyright: (c) 2026, lackerok
# GNU General Public License v3.0+

from __future__ import annotations

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Create or update a UTF-8 text file
version_added: "1.0.0"
description:
  - Creates a text file with specified content.
  - Updates the file only when its content changes.
  - Supports check mode.
options:
  path:
    description: Path to the file on the target host.
    type: path
    required: true
  content:
    description: Text to write to the file.
    type: str
    required: true
author:
  - lackerok (@lackerok)
'''

EXAMPLES = r'''
- name: Create a text file
  my_own_namespace.yandex_cloud_elk.my_own_module:
    path: /tmp/example.txt
    content: "Hello from Ansible!"
'''

RETURN = r'''
path:
  description: Path of the managed file.
  type: str
  returned: success
  sample: /tmp/example.txt
'''

import os
import tempfile

from ansible.module_utils.basic import AnsibleModule


def main():
    module = AnsibleModule(
        argument_spec=dict(
            path=dict(type="path", required=True),
            content=dict(type="str", required=True),
        ),
        supports_check_mode=True,
    )

    path = os.path.abspath(module.params["path"])
    desired = module.params["content"].encode("utf-8")
    parent = os.path.dirname(path) or "."

    try:
        if not os.path.isdir(parent):
            module.fail_json(
                msg="Parent directory does not exist",
                path=path
            )

        if os.path.islink(path) or (
            os.path.exists(path) and not os.path.isfile(path)
        ):
            module.fail_json(
                msg="Expected a regular file",
                path=path
            )

        try:
            with open(path, "rb") as current:
                changed = current.read(len(desired) + 1) != desired
        except FileNotFoundError:
            changed = True

        if changed and not module.check_mode:
            with tempfile.NamedTemporaryFile(
                dir=parent, delete=False
            ) as tmp:
                module.add_cleanup_file(tmp.name)
                tmp.write(desired)

            module.atomic_move(tmp.name, path)

    except OSError as error:
        module.fail_json(msg=str(error), path=path)

    module.exit_json(changed=changed, path=path)


if __name__ == "__main__":
    main()

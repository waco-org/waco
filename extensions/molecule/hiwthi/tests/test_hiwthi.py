import os

import pytest
import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']
).get_hosts('all')


@pytest.mark.parametrize('command', ['age --version', 'mise --version', 'uv --version'])
def test_tools(host, command):
    assert host.run(command).rc == 0


# The release replaced the fake 0.0.0
def test_hiwthi(host):
    f = host.file('/usr/local/bin/hiwthi')
    assert f.user == 'root' and f.mode == 0o755
    assert host.check_output('/usr/local/bin/hiwthi --version') == 'hiwthi 0.0.1'

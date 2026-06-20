#!/bin/bash

# Install vscode extensions as root.
code-server --install-extension /teros.teroshdl.vsix
code-server --install-extension /wavetrace.wavetrace.vsix

# A hack to stop the TerosHDL extension from showing release notes on starting
# up docker image, by extracting and setting the version number.
unzip -q -d teros-pkg /teros.teroshdl.vsix
teros_version="$(cat teros-pkg/extension/package.json | jq -r '.version')"
teros_ext_path="$HOME/.local/share/code-server/extensions/teros-technology.teroshdl-$teros_version"
echo "{\"changelog\":{\"lastversion\":\"$teros_version\"}}" > "$teros_ext_path/user.teros-hdl.config.json"
rm -rf teros-pkg

# Setup coder directories.
mkdir -p /home/coder/.local/share/code-server/User

# Setup configuration files.
mv -f /vscode-settings.json /home/coder/.local/share/code-server/User/settings.json
mv -f /teros-config.json /home/coder/.prj_config.teros

# Copy over extensions.
cp -r ~/.local/share/code-server/extensions /home/coder/.local/share/code-server/

# Adjust permissions.
# chown -R coder:coder /home/coder/.local
# chown -R coder:coder /home/coder/.prj_config.teros
chown -R coder:coder /home/coder

# Cleanup.
rm -f /teros.teroshdl.vsix
rm -f /wavetrace.wavetrace.vsix
rm -f /setup-coder.sh

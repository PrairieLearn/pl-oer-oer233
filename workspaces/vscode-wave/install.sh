#!/bin/bash

# Currently, autograder uses iverilog 10.2 while Debian 11 has iverilog 11.0,
# so we install old version from Debian 10 (buster) for compatibility.
pushd /etc/apt
cp sources.list sources.list.orig
echo 'deb http://deb.debian.org/debian buster main' >> sources.list
apt-get update
apt-get install -y iverilog=10.2-1.1
mv sources.list.orig sources.list
popd

ln -s /usr/bin/clang-11 /usr/bin/clang
ln -s /usr/bin/clang++-11 /usr/bin/clang++
ln -s /usr/bin/clang-cpp-11 /usr/bin/clang-cpp

chmod +x /usr/local/bin/spim-datapath
chmod +x /usr/local/bin/spim-vasm

# Cleanup.
apt-get clean
rm -rf /var/lib/apt/lists/*
rm -f /install.sh
find /tmp -not -path /tmp -delete

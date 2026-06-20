#!/bin/bash

apt update
apt install -y software-properties-common
add-apt-repository ppa:rock-core/qt4

apt-get -y install unzip wget gconf-service libasound2 libatk1.0-0 libc6 libcairo2 libcups2 libdbus-1-3 libexpat1 libfontconfig1 libgcc1 libgconf-2-4 libgdk-pixbuf2.0-0 libglib2.0-0 libgtk-3-0 libnspr4 libpango-1.0-0 libpangocairo-1.0-0 libstdc++6 libx11-6 libx11-xcb1 libxcb1 libxcomposite1 libxcursor1 libxdamage1 libxext6 libxfixes3 libxi6 libxrandr2 libxrender1 libxss1 libxtst6 ca-certificates fonts-liberation libappindicator1 libnss3 libxkbcommon-x11-0 lsb-release xdg-utils wget python3 python3-pip qt4-default clang-6.0 iverilog gtkwave

apt-get -y install qt5-default

ln -s /usr/bin/clang-6.0 /usr/bin/clang
ln -s /usr/bin/clang++-6.0 /usr/bin/clang++
ln -s /usr/bin/clang-cpp-6.0 /usr/bin/clang-cpp

chmod +x /usr/local/bin/QtSpim-datapath
chmod +x /usr/local/bin/spim-datapath
chmod +x /usr/local/bin/spim-vasm

rm /install.sh

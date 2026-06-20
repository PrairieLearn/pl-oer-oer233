apt update
apt upgrade -y
apt install -y clang-6.0 make unzip iverilog

ln -s /usr/bin/clang-6.0 /usr/bin/clang
ln -s /usr/bin/clang++-6.0 /usr/bin/clang++
ln -s /usr/bin/clang-cpp-6.0 /usr/bin/clang-cpp

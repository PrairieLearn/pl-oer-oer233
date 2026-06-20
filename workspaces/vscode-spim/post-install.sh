# Set up SPIM assembler

chmod +x /usr/bin/spim-datapath
ln -s /usr/bin/spim-datapath /usr/bin/spim
ln -s /usr/bin/spim-datapath /home/coder/spim-datapath

# End user doesn't need a copy of this script, delete ourselves
rm /pre-install.sh
rm /post-install.sh

#!/data/data/com.termux/files/usr/bin/bash

echo -e "\033[1;36m"
echo "╔══════════════════════════════════════════════════╗"
echo "║      Number Information Tool Installer           ║"
echo "╚══════════════════════════════════════════════════╝"
echo -e "\033[0m"

echo -e "\033[1;32m[*] Updating packages...\033[0m"
pkg update -y && pkg upgrade -y

echo -e "\033[1;32m[*] Installing dependencies...\033[0m"
pkg install python -y
pkg install git -y
pkg install curl -y
pkg install jq -y

echo -e "\033[1;32m[*] Installing Python packages...\033[0m"
pip install --upgrade pip
pip install phonenumbers requests colorama

echo -e "\033[1;32m[*] Setting up tool...\033[0m"
chmod +x numinfo.py

echo -e "\033[1;32m[*] Creating symbolic link...\033[0m"
ln -sf $(pwd)/numinfo.py $PREFIX/bin/numinfo

echo -e "\033[1;32m[*] Creating shortcut commands...\033[0m"

# Create a bash script in ~/.shortcuts for easier access
mkdir -p ~/.shortcuts
cat > ~/.shortcuts/numinfo << EOF
#!/data/data/com.termux/files/usr/bin/bash
cd $(pwd)
python numinfo.py
EOF

chmod +x ~/.shortcuts/numinfo

echo -e "\033[1;32m[*] Creating desktop entry...\033[0m"
mkdir -p ~/.termux
cat > ~/.termux/tasker/numinfo.sh << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
cd $HOME/number-info-tool
python numinfo.py
EOF

chmod +x ~/.termux/tasker/numinfo.sh

echo -e "\033[1;36m"
echo "╔══════════════════════════════════════════════════╗"
echo "║          Installation Complete!                  ║"
echo "╠══════════════════════════════════════════════════╣"
echo "║ Usage Options:                                   ║"
echo "║   • Run: numinfo                                 ║"
echo "║   • Run: python numinfo.py                       ║"
echo "║   • Use ~/.shortcuts/numinfo                     ║"
echo "║                                                  ║"
echo "║ Features:                                        ║"
echo "║   ✓ Phone number validation                      ║"
echo "║   ✓ Carrier detection                            ║"
echo "║   ✓ Location information                         ║"
echo "║   ✓ Timezone detection                           ║"
echo "║   ✓ Multiple format display                      ║"
echo "║   ✓ Batch processing                             ║"
echo "║   ✓ Country code reference                       ║"
echo "╚══════════════════════════════════════════════════╝"
echo -e "\033[0m"

echo -e "\033[1;33mTo start the tool, type: numinfo\033[0m"
echo -e "\033[1;33mOr: python numinfo.py\033[0m"
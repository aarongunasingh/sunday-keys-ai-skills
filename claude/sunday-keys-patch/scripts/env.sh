# shared by the .sh files. Everything these scripts produce (screenshots, recordings) lands in the CURRENT folder, so cd to a work folder first.
D="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -W)"
[ -f "$D/local.env" ] && . <(tr -d '\r' < "$D/local.env")             # your own settings, see references/setup.md
PY="${SK_PY:-$APPDATA/uv/tools/mcp/Scripts/python.exe}"              # any Python with the 'mcp' package
PM="$APPDATA/uv/tools/pymobiledevice3/Scripts/python.exe"            # the recorder's Python
IC="$LOCALAPPDATA/Programs/iphone-control/iphone-control.exe"
export SK_UDID IPHONE_CONTROL_LANG=en PYTHONIOENCODING=utf-8 PYTHONUTF8=1

#!/usr/bin/env bash
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
PORT="${1:-8765}"
echo "🚀 本地游戏 Demo 服务已启动："
echo "  3D 赛博射击《NEON VALKYRIE 3D》 : http://127.0.0.1:${PORT}/3d-neon-valkyrie/index.html"
echo "  2D 晴空奇幻《SUNLIT BLADE 2D》  : http://127.0.0.1:${PORT}/2d-sunlit-blade/index.html"
echo "按 Ctrl+C 停止服务"
python3 -m http.server "$PORT" --directory "$DIR"

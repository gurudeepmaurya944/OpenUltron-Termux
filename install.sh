#!/data/data/com.termux/files/usr/bin/bash
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"
PREFIX="${PREFIX:-/data/data/com.termux/files/usr}"
MODEL="$ROOT/models/qwen2.5-0.5b-instruct-q3_k_m.gguf"

pkg update -y
pkg install -y git cmake clang make ninja curl python

mkdir -p "$ROOT/models"

if [ ! -s "$MODEL" ]; then
    echo "Downloading Qwen model..."
    curl -L --fail --retry 3 \
    "https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/Qwen2.5-0.5B-Instruct-Q3_K_M.gguf" \
    -o "$MODEL"
fi

if [ ! -x "$ROOT/llama.cpp/build/bin/llama-completion" ]; then
    if [ ! -d "$ROOT/llama.cpp/.git" ]; then
        git clone https://github.com/ggml-org/llama.cpp.git "$ROOT/llama.cpp"
    fi

    cd "$ROOT/llama.cpp"
    cmake -B build -DCMAKE_BUILD_TYPE=Release -DGGML_OPENMP=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=ON -DLLAMA_BUILD_SERVER=OFF -DLLAMA_BUILD_APP=OFF
    cmake --build build --config Release -j2
fi

cat > "$PREFIX/bin/ultron" <<LAUNCHER
#!/data/data/com.termux/files/usr/bin/bash
cd "$ROOT"
exec python "$ROOT/ultron/main.py" "\$@"
LAUNCHER

chmod +x "$PREFIX/bin/ultron"
chmod +x "$ROOT/install.sh"

touch "$HOME/.bashrc"
sed -i '/# OpenUltron green terminal prompt/d; /Gurudeep@OpenUltron/d' "$HOME/.bashrc"
cat >> "$HOME/.bashrc" <<'PROMPT'

# OpenUltron green terminal prompt
export PS1='\[\033[1;32m\]Gurudeep@OpenUltron:\w\$ \[\033[0m\]'
PROMPT

export PS1='\[\033[1;32m\]Gurudeep@OpenUltron:\w\$ \[\033[0m\]' 

echo "ULTRON installation completed!"
cd "$ROOT"
exec bash -i

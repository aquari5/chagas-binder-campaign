#!/bin/bash
# Dozor nad biegiem pdl1-kara (nota 72). Loguje status co 5 min, na koncu sciaga wyjscie.
# Odlaczony przez odlacz.py, wiec przezyje koniec sesji agenta (ale nie reboot).
set -u
export PATH="$HOME/bialka-env/.venv/bin:$PATH"
K=aquari5/pdl1-kara
L=$HOME/bialka-env/chagas/pdl1kara.log
W=$HOME/bialka-env/chagas/wyn_pdl1kara
MASK="s|$(cat $HOME/.kaggle/access_token)|<KLUCZ>|g"
mkdir -p "$W"
for i in $(seq 1 700); do           # 700 x 5 min = ~58 h (kolejka TPU trwa 1-2 dni)
    S=$(kaggle kernels status $K 2>&1 | sed -e "$MASK" | grep -o 'KernelWorkerStatus\.[A-Z_]*')
    Q=$(kaggle quota --format csv 2>/dev/null | grep -i '^GPU' | tr -d ' ')
    echo "$(date '+%d.%m %H:%M:%S') $S  GPU:$Q" >> "$L"
    case "$S" in
        *COMPLETE*|*ERROR*|*CANCEL*)
            echo "$(date '+%H:%M:%S') koniec ze statusem $S, sciagam wyjscie" >> "$L"
            kaggle kernels output $K -p "$W" 2>&1 | sed -e "$MASK" >> "$L"
            find "$W" -name "._*" -delete 2>/dev/null
            echo "--- pliki ---" >> "$L"
            ls -la "$W" >> "$L" 2>&1
            break ;;
    esac
    sleep 300
done
echo "$(date '+%H:%M:%S') dozor zakonczony" >> "$L"

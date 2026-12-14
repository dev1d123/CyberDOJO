#!/usr/bin/env bash
# Regenera datos/tablas y compila todos los documentos LaTeX de la entrega.
# Uso:  bash compilar.sh            (todos)
#       bash compilar.sh 02-planificacion/presupuesto.tex   (uno)
set -u
RAIZ="$(cd "$(dirname "$0")" && pwd)"
cd "$RAIZ"
python comun/generar_datos.py > /dev/null || { echo "Fallo generar_datos.py"; exit 1; }

if [ $# -gt 0 ]; then LISTA="$*"; else
  LISTA=$(find . -name "*.tex" -not -path "./comun/*" | sort)
fi

FALLOS=0
for f in $LISTA; do
  dir=$(dirname "$f"); base=$(basename "$f" .tex)
  ( cd "$dir" && for i in 1 2; do pdflatex -interaction=nonstopmode -halt-on-error "$base.tex" > "$base.build.log" 2>&1 || exit 1; done )
  if [ $? -eq 0 ]; then
    echo "OK    $f"
    rm -f "$dir/$base".{aux,log,out,toc,nav,snm,vrb,lof,lot,build.log}
  else
    echo "ERROR $f  (ver $dir/$base.build.log)"; FALLOS=$((FALLOS+1))
  fi
done
echo "Documentos con error: $FALLOS"

FROM sagemath/sagemath:10.10
RUN sage -pip install --no-cache-dir z3-solver==5.5.0.0 jupyterlab==4.6.7 && sage -python -c "import z3, sympy, jupyterlab"

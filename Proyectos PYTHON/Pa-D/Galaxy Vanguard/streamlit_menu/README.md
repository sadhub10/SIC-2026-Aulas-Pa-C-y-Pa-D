# Menú Galaxy Vanguard (Streamlit)

Versión con menú principal y una página por sección del proyecto.

Desde la raíz del repositorio:

    pip install -r streamlit_menu/requirements.txt
    streamlit run streamlit_menu/Inicio.py

Archivos:
- `Inicio.py`: menú principal (equipo, descripción, botones).
- `pages/1..4_*.py`: una página por sección (IPC y canasta, salario mínimo, poder adquisitivo, supermercados).
- `ui.py`: estilos y piezas compartidas. La paleta está al inicio del archivo.
- `graficos.py`: figuras Plotly. `datos.py`: lectura de `data/processed/` y `outputs/tablas/`.

Para editar integrantes o la descripción, ver las constantes al inicio de `Inicio.py`.

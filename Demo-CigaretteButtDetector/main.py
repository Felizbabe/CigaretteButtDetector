"""Main entry point for the Cigarette Butt Detection Streamlit App.
"""

import streamlit.web.cli as stcli
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

if __name__ == '__main__':
    sys.argv = ['streamlit', 'run', 'app/streamlit_app.py']
    sys.exit(stcli.main())
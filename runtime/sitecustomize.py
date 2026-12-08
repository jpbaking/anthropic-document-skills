"""anthropic-document-skills runtime: Windows compatibility for the document skills.

Installed only into the toolkit's own virtual environment on Windows. The
skills' LibreOffice wrapper (scripts/office/soffice.py) probes for Unix domain
sockets through socket.AF_UNIX. Windows 10 1803 and later support them, but
CPython on Windows does not define the constant, so the probe raises
AttributeError and every LibreOffice call fails. Define it only when this
machine can really create such a socket; otherwise leave Python unchanged.
"""

import socket
import sys

if sys.platform == "win32" and not hasattr(socket, "AF_UNIX"):
    try:
        socket.socket(1, socket.SOCK_STREAM).close()
    except OSError:
        pass
    else:
        socket.AF_UNIX = 1

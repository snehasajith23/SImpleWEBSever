import platform
import socket

from django.shortcuts import render


def home(request):

    specs = {
        'hostname': socket.gethostname(),
        'os': platform.system(),
        'processor': platform.processor() or "Not Available",
        'architecture': platform.architecture()[0],
        'python_version': platform.python_version(),
    }

    return render(
        request,
        'laptop/index.html',
        specs
    )

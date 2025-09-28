#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys

# funcion para ejecutar el servidor
def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'datosedu.settings') # cofiguracion del proyecto
    # importa la funcion execute_from_command_line de django
    try:
        from django.core.management import execute_from_command_line # importa la funcion execute_from_command_line de django
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

from types import SimpleNamespace

import glcontext
import moderngl


def headless_context():
    backend = glcontext.get_backend_by_name('egl')(mode='standalone', glversion=330)
    moderngl.init(SimpleNamespace(load_opengl_function=backend.load))
    return backend


moderngl.headless_context = headless_context

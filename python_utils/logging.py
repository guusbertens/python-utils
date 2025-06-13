# MIT License
#
# Copyright (c) 2025 Guus Bertens
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.

import logging

def get_name_for(obj):
    '''
    Given an object, returns a string like

        mymodule.Object<567abc>

    This is useful in log files.
    '''
    t = type(obj)
    i = id(obj)
    return f'{t.__module__}.{t.__qualname__}<{i:x}>'

def get_logger_for(obj):
    '''
    Returns a logger with a name formatted for <obj>.
    '''
    return logging.getLogger(get_name_for(obj))

class LoggerMixin:
    '''
    After __init__, this class provides a self.logger with a sensible name.
    '''

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.logger = get_logger_for(self)

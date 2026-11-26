#    Copyright (C) 2008 Jeremy S. Sanders
#    Email: Jeremy Sanders <jeremy@jeremysanders.net>
#
#    This file is part of Veusz.
#
#    Veusz is free software: you can redistribute it and/or modify it
#    under the terms of the GNU General Public License as published by
#    the Free Software Foundation, either version 2 of the License, or
#    (at your option) any later version.
#
#    Veusz is distributed in the hope that it will be useful, but
#    WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU
#    General Public License for more details.
#
#    You should have received a copy of the GNU General Public License
#    along with Veusz. If not, see <https://www.gnu.org/licenses/>.
#
##############################################################################

"""A convenience module to import used Qt symbols from."""

import qtpy
from qtpy.compat import isalive
from qtpy.QtCore import *
from qtpy.QtCore import Property, Signal, Slot
from qtpy.QtGui import *
from qtpy.QtPrintSupport import *
from qtpy.QtSvg import *
if qtpy.QT6:
    from qtpy.QtSvgWidgets import *
from qtpy.QtWidgets import *
from qtpy.uic import loadUi


pyqtProperty = Property
pyqtSignal = Signal
pyqtSlot = Slot

QT_VERSION_STR = qtpy.QT_VERSION
QT_BINDING_NAME = qtpy.API_NAME
QT_BINDING_VERSION = qVersion()
IS_PYQT = qtpy.API_NAME.startswith("PyQt")


# noinspection pep8-naming
class sip:
    @staticmethod
    def isdeleted(*args: object) -> bool:
        return not isalive(*args)


if qtpy.QT5:
    from functools import partialmethod

    _QFontDatabase = QFontDatabase

    class QFontDatabase(_QFontDatabase):
        @staticmethod
        def families() -> list[str]:
            return list(_QFontDatabase().families())

        @staticmethod
        def styles(family: str) -> list[str]:
            return list(_QFontDatabase().styles(family))

    QDropEvent.modifiers = partialmethod(QDragMoveEvent.keyboardModifiers)
    QDropEvent.position = partialmethod(QDropEvent.posF)
    QDragMoveEvent.modifiers = partialmethod(QDragMoveEvent.keyboardModifiers)
    QDragMoveEvent.position = partialmethod(QDragMoveEvent.posF)

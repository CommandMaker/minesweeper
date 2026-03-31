#
# Copyright (C) 2026  Command_maker
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

from typing import TypeVar


V = TypeVar('V')

def enqueue(queue: list[V], element: V) -> None:
    queue += [element]


def dequeue(queue: list[V]) -> V:
    if is_queue_empty(queue):
        raise IndexError('Cannot dequeue an empty queue')

    return queue.pop(0)


def is_queue_empty(queue: list[V]) -> bool:
    return len(queue) == 0
